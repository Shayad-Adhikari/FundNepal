from django.contrib import admin
from .models import Campaign, CampaignUpdate

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ['title', 'creator', 'category', 'target_amount', 'current_amount', 'progress_percentage', 'status', 'featured', 'trending', 'created_at']
    list_filter = ['category', 'status', 'location', 'featured', 'trending', 'created_at']
    search_fields = ['title', 'description', 'creator__username', 'creator__first_name', 'creator__last_name']
    readonly_fields = ['current_amount', 'created_at', 'updated_at']
    list_editable = ['featured', 'trending', 'status']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'category', 'cover_image')
        }),
        ('Financial', {
            'fields': ('target_amount', 'current_amount')
        }),
        ('Location', {
            'fields': ('location', 'location_detail')
        }),
        ('Settings', {
            'fields': ('creator', 'status', 'featured', 'trending', 'end_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def progress_percentage(self, obj):
        return f"{obj.progress_percentage:.1f}%"
    progress_percentage.short_description = 'Progress'

@admin.register(CampaignUpdate)
class CampaignUpdateAdmin(admin.ModelAdmin):
    list_display = ['title', 'campaign', 'created_at']
    list_filter = ['created_at', 'campaign__category']
    search_fields = ['title', 'content', 'campaign__title']
    readonly_fields = ['created_at', 'updated_at']
