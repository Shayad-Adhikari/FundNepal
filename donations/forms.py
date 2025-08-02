from django import forms
from .models import Donation

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ['amount', 'message', 'is_anonymous', 'donor_name']
        widgets = {
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'step': '0.01',
                'placeholder': 'Enter amount'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Leave a message (optional)'
            }),
            'donor_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name (if anonymous)'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['is_anonymous'].widget.attrs.update({'class': 'form-check-input'})
        
        # Make donor_name required if anonymous
        if self.data.get('is_anonymous'):
            self.fields['donor_name'].required = True
    
    def clean(self):
        cleaned_data = super().clean()
        is_anonymous = cleaned_data.get('is_anonymous')
        donor_name = cleaned_data.get('donor_name')
        
        if is_anonymous and not donor_name:
            raise forms.ValidationError("Please provide a name for anonymous donations.")
        
        return cleaned_data 