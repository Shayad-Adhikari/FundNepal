from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class Campaign(models.Model):
    CATEGORY_CHOICES = [
        ('medical', 'Medical'),
        ('education', 'Education'),
        ('disaster_relief', 'Disaster Relief'),
        ('community', 'Community Development'),
        ('environment', 'Environment'),
        ('animals', 'Animal Welfare'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('paused', 'Paused'),
        ('cancelled', 'Cancelled'),
    ]
    
    # Nepal districts for location
    NEPAL_DISTRICTS = [
        ('kathmandu', 'Kathmandu'),
        ('lalitpur', 'Lalitpur'),
        ('bhaktapur', 'Bhaktapur'),
        ('pokhara', 'Pokhara'),
        ('biratnagar', 'Biratnagar'),
        ('birgunj', 'Birgunj'),
        ('dharan', 'Dharan'),
        ('butwal', 'Butwal'),
        ('nepalgunj', 'Nepalgunj'),
        ('dhangadhi', 'Dhangadhi'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    cover_image = models.ImageField(upload_to='campaign_covers/')
    location = models.CharField(max_length=20, choices=NEPAL_DISTRICTS)
    location_detail = models.CharField(max_length=100, blank=True)
    
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='campaigns')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    end_date = models.DateField(null=True, blank=True)
    
    featured = models.BooleanField(default=False)
    trending = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('campaign_detail', kwargs={'pk': self.pk})
    
    @property
    def progress_percentage(self):
        if self.target_amount > 0:
            return min((self.current_amount / self.target_amount) * 100, 100)
        return 0
    
    @property
    def is_completed(self):
        return self.current_amount >= self.target_amount
    
    @property
    def days_left(self):
        if self.end_date:
            delta = self.end_date - timezone.now().date()
            return max(delta.days, 0)
        return None
    
    @property
    def donor_count(self):
        return self.donations.count()

class CampaignUpdate(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='updates')
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='campaign_updates/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.campaign.title} - {self.title}"
