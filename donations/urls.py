from django.urls import path
from . import views

urlpatterns = [
    path('donate/<int:campaign_id>/', views.donate, name='donate'),
    path('history/', views.donation_history, name='donation_history'),
    path('campaign/<int:campaign_id>/donations/', views.campaign_donations, name='campaign_donations'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('verify-khalti-payment/', views.verify_khalti_payment, name='verify_khalti_payment'),
    path('stats/', views.donation_stats, name='donation_stats'),
] 