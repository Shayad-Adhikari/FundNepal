from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
import requests
from .models import Donation
from .forms import DonationForm
from campaigns.models import Campaign

@login_required
def donate(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.campaign = campaign
            donation.donor = request.user
            
            # Simulate payment processing
            donation.payment_status = 'completed'
            donation.save()
            
            messages.success(request, f'Thank you for your donation of ${donation.amount}!')
            return redirect('campaign_detail', pk=campaign_id)
    else:
        form = DonationForm()
    
    return render(request, 'donations/donate.html', {
        'form': form,
        'campaign': campaign
    })

@login_required
def donation_history(request):
    donations = Donation.objects.filter(donor=request.user).order_by('-created_at')
    
    # Calculate total donated
    total_donated = sum(donation.amount for donation in donations if donation.payment_status == 'completed')
    
    context = {
        'donations': donations,
        'total_donated': total_donated,
    }
    return render(request, 'donations/donation_history.html', context)

@login_required
def campaign_donations(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    
    # Check if user is the campaign creator
    if request.user != campaign.creator:
        messages.error(request, 'You can only view donations for your own campaigns.')
        return redirect('campaign_detail', pk=campaign_id)
    
    donations = campaign.donations.filter(payment_status='completed').order_by('-created_at')
    
    context = {
        'campaign': campaign,
        'donations': donations,
    }
    return render(request, 'donations/campaign_donations.html', context)

@csrf_exempt
@require_POST
def process_payment(request):
    """Simulate payment processing - in a real app, this would integrate with a payment gateway"""
    try:
        amount = request.POST.get('amount')
        campaign_id = request.POST.get('campaign_id')
        
        if not amount or not campaign_id:
            return JsonResponse({'success': False, 'error': 'Missing required fields'})
        
        # In a real implementation, you would:
        # 1. Validate the payment with the payment gateway
        # 2. Process the transaction
        # 3. Return success/failure response
        
        # For simulation, we'll just return success
        return JsonResponse({
            'success': True,
            'transaction_id': f'TXN-{campaign_id}-{amount}',
            'message': 'Payment processed successfully'
        })
        
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})

def donation_stats(request):
    """API endpoint for donation statistics"""
    total_donations = Donation.objects.filter(payment_status='completed').count()
    total_amount = sum(donation.amount for donation in Donation.objects.filter(payment_status='completed'))
    
    return JsonResponse({
        'total_donations': total_donations,
        'total_amount': float(total_amount),
    })

@csrf_exempt
@require_POST
def verify_khalti_payment(request):
    """Verify Khalti payment and process donation"""
    try:
        # Get the payment data from request
        data = json.loads(request.body)
        token = data.get('token')
        amount = data.get('amount')
        
        # Khalti verification URL
        url = "https://khalti.com/api/v2/payment/verify/"
        
        # Headers for Khalti API
        headers = {
            "Authorization": "Key test_secret_key_75e1e2930c9b48acbd2c4d14646b8cf1",  # Replace with your secret key
            "Content-Type": "application/json",
        }
        
        # Data to send to Khalti
        payload = {
            "token": token,
            "amount": amount
        }
        
        # Make request to Khalti
        response = requests.post(url, headers=headers, json=payload)
        response_data = response.json()
        
        if response.status_code == 200:
            # Payment verified successfully
            return JsonResponse({
                'success': True,
                'message': 'Payment verified successfully',
                'data': response_data
            })
        else:
            # Payment verification failed
            return JsonResponse({
                'success': False,
                'message': 'Payment verification failed',
                'error': response_data
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'Error processing payment',
            'error': str(e)
        })
