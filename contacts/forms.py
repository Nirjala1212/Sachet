from django import forms
from .models import TrustedContact
import re


class TrustedContactForm(forms.ModelForm):

    class Meta:
        model = TrustedContact

        fields = (
            'name',
            'phone_number',
            'email',
            'relationship',
            'is_primary',
        )

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter contact name'
            }),

            'phone_number': forms.TextInput(attrs={
                'placeholder': '+97798XXXXXXXX',
                'type': 'tel'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email address'
            }),

            'relationship': forms.TextInput(attrs={
                'placeholder': 'Mother, Father, Friend...'
            }),
        }

    def clean_phone_number(self):

        phone = self.cleaned_data['phone_number']

        phone = re.sub(r'[\s-]', '', phone)

        if not re.fullmatch(r'\+?[0-9]{7,15}', phone):

            raise forms.ValidationError(
                'Please enter a valid phone number.'
            )

        return phone