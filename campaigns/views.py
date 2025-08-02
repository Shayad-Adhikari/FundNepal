from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Campaign, CampaignUpdate
from .forms import CampaignForm, CampaignUpdateForm, CampaignSearchForm
from donations.models import Donation

def home(request):
    featured_campaigns = Campaign.objects.filter(featured=True, status='active')[:6]
    trending_campaigns = Campaign.objects.filter(trending=True, status='active')[:6]
    recent_campaigns = Campaign.objects.filter(status='active')[:6]
    
    # Get statistics
    total_campaigns = Campaign.objects.filter(status='active').count()
    total_donations = Donation.objects.filter(payment_status='completed').count()
    total_raised = sum(donation.amount for donation in Donation.objects.filter(payment_status='completed'))
    
    context = {
        'featured_campaigns': featured_campaigns,
        'trending_campaigns': trending_campaigns,
        'recent_campaigns': recent_campaigns,
        'total_campaigns': total_campaigns,
        'total_donations': total_donations,
        'total_raised': total_raised,
    }
    return render(request, 'campaigns/home.html', context)

class CampaignListView(ListView):
    model = Campaign
    template_name = 'campaigns/campaign_list.html'
    context_object_name = 'campaigns'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = Campaign.objects.filter(status='active')
        
        # Get search parameters
        search = self.request.GET.get('search')
        category = self.request.GET.get('category')
        location = self.request.GET.get('location')
        sort_by = self.request.GET.get('sort_by', 'newest')
        
        # Apply filters
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(location_detail__icontains=search)
            )
        
        if category:
            queryset = queryset.filter(category=category)
        
        if location:
            queryset = queryset.filter(location=location)
        
        # Apply sorting
        if sort_by == 'oldest':
            queryset = queryset.order_by('created_at')
        elif sort_by == 'trending':
            queryset = queryset.filter(trending=True).order_by('-created_at')
        elif sort_by == 'target_high':
            queryset = queryset.order_by('-target_amount')
        elif sort_by == 'target_low':
            queryset = queryset.order_by('target_amount')
        else:  # newest
            queryset = queryset.order_by('-created_at')
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = CampaignSearchForm(self.request.GET)
        return context

class CampaignDetailView(DetailView):
    model = Campaign
    template_name = 'campaigns/campaign_detail.html'
    context_object_name = 'campaign'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        campaign = self.get_object()
        
        # Get recent donations
        context['recent_donations'] = campaign.donations.filter(
            payment_status='completed'
        ).order_by('-created_at')[:10]
        
        # Get campaign updates
        context['updates'] = campaign.updates.all()[:5]
        
        # Get related campaigns
        context['related_campaigns'] = Campaign.objects.filter(
            category=campaign.category,
            status='active'
        ).exclude(id=campaign.id)[:3]
        
        return context

class CampaignCreateView(LoginRequiredMixin, CreateView):
    model = Campaign
    form_class = CampaignForm
    template_name = 'campaigns/campaign_form.html'
    success_url = reverse_lazy('campaign_list')
    
    def form_valid(self, form):
        form.instance.creator = self.request.user
        messages.success(self.request, 'Campaign created successfully!')
        return super().form_valid(form)

class CampaignUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Campaign
    form_class = CampaignForm
    template_name = 'campaigns/campaign_form.html'
    
    def test_func(self):
        campaign = self.get_object()
        return self.request.user == campaign.creator
    
    def form_valid(self, form):
        messages.success(self.request, 'Campaign updated successfully!')
        return super().form_valid(form)

class CampaignDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Campaign
    template_name = 'campaigns/campaign_confirm_delete.html'
    success_url = reverse_lazy('campaign_list')
    
    def test_func(self):
        campaign = self.get_object()
        return self.request.user == campaign.creator
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Campaign deleted successfully!')
        return super().delete(request, *args, **kwargs)

@login_required
def campaign_update_create(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    
    # Check if user is the campaign creator
    if request.user != campaign.creator:
        messages.error(request, 'You can only add updates to your own campaigns.')
        return redirect('campaign_detail', pk=campaign_id)
    
    if request.method == 'POST':
        form = CampaignUpdateForm(request.POST, request.FILES)
        if form.is_valid():
            update = form.save(commit=False)
            update.campaign = campaign
            update.save()
            messages.success(request, 'Campaign update added successfully!')
            return redirect('campaign_detail', pk=campaign_id)
    else:
        form = CampaignUpdateForm()
    
    return render(request, 'campaigns/campaign_update_form.html', {
        'form': form,
        'campaign': campaign
    })

def category_campaigns(request, category):
    campaigns = Campaign.objects.filter(
        category=category,
        status='active'
    ).order_by('-created_at')
    
    context = {
        'campaigns': campaigns,
        'category': dict(Campaign.CATEGORY_CHOICES).get(category, category),
    }
    return render(request, 'campaigns/category_campaigns.html', context)
