from django.contrib import admin
from .models import Donation

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ['display_name', 'campaign', 'amount', 'payment_status', 'created_at']
    list_filter = ['payment_status', 'is_anonymous', 'created_at', 'campaign__category']
    search_fields = ['donor_name', 'donor__username', 'campaign__title', 'transaction_id']
    readonly_fields = ['transaction_id', 'created_at']
    
    fieldsets = (
        ('Donation Information', {
            'fields': ('campaign', 'amount', 'message')
        }),
        ('Donor Information', {
            'fields': ('donor', 'donor_name', 'is_anonymous')
        }),
        ('Payment Information', {
            'fields': ('payment_status', 'transaction_id')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def display_name(self, obj):
        return obj.display_name
    display_name.short_description = 'Donor'
