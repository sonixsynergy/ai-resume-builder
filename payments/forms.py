from django import forms
from .models import Payment


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_screenshot', 'upi_transaction_id']
        widgets = {
            'payment_screenshot': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
                'id': 'paymentScreenshot'
            }),
            'upi_transaction_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'UPI Transaction ID (optional)',
            }),
        }

    def clean_payment_screenshot(self):
        screenshot = self.cleaned_data.get('payment_screenshot')
        if screenshot:
            if screenshot.size > 10 * 1024 * 1024:  # 10MB
                raise forms.ValidationError("Screenshot size must be less than 10 MB.")
            valid_types = ['image/jpeg', 'image/png', 'image/jpg', 'image/webp']
            if screenshot.content_type not in valid_types:
                raise forms.ValidationError("Only JPG, PNG, or WebP images are allowed.")
        return screenshot
