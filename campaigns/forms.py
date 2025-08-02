from django import forms
from .models import Campaign, CampaignUpdate

class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = [
            'title', 'description', 'category', 'target_amount',
            'cover_image', 'location', 'location_detail', 'end_date'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'target_amount': forms.NumberInput(attrs={'min': '1', 'step': '0.01'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class CampaignUpdateForm(forms.ModelForm):
    class Meta:
        model = CampaignUpdate
        fields = ['title', 'content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 6}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class CampaignSearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search campaigns...'
        })
    )
    category = forms.ChoiceField(
        choices=[('', 'All Categories')] + Campaign.CATEGORY_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    location = forms.ChoiceField(
        choices=[('', 'All Locations')] + Campaign.NEPAL_DISTRICTS,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    sort_by = forms.ChoiceField(
        choices=[
            ('newest', 'Newest First'),
            ('oldest', 'Oldest First'),
            ('trending', 'Trending'),
            ('target_high', 'Highest Target'),
            ('target_low', 'Lowest Target'),
        ],
        required=False,
        initial='newest',
        widget=forms.Select(attrs={'class': 'form-control'})
    ) 