from django.db import models
from django.contrib.auth.models import User
from campaigns.models import Campaign

class Donation(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='donations')
    donor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    
    # For anonymous donations
    donor_name = models.CharField(max_length=100, blank=True)
    is_anonymous = models.BooleanField(default=False)
    
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True)
    
    # Payment simulation
    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('completed', 'Completed'),
            ('failed', 'Failed'),
        ],
        default='completed'  # Simulating successful payment
    )
    
    transaction_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        donor_display = self.donor_name if self.is_anonymous else (self.donor.username if self.donor else 'Anonymous')
        return f"{donor_display} - ${self.amount} - {self.campaign.title}"
    
    def save(self, *args, **kwargs):
        # If donor is provided, use their name
        if self.donor and not self.donor_name:
            self.donor_name = self.donor.get_full_name() or self.donor.username
        
        # Generate transaction ID if not provided
        if not self.transaction_id:
            import uuid
            self.transaction_id = f"TXN-{uuid.uuid4().hex[:8].upper()}"
        
        super().save(*args, **kwargs)
        
        # Update campaign current amount
        if self.payment_status == 'completed':
            self.campaign.current_amount = sum(
                donation.amount for donation in self.campaign.donations.filter(payment_status='completed')
            )
            self.campaign.save()
    
    @property
    def display_name(self):
        if self.is_anonymous:
            return self.donor_name or 'Anonymous'
        return self.donor.get_full_name() if self.donor else self.donor_name
