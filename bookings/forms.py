from django import forms
from django.utils import timezone
from .models import Booking

class BookingForm(forms.ModelForm):

    class Meta:

        model = Booking

        fields = [
            'customer_name',
            'mobile_number',
            'email',
            'service',
            'booking_date',
            'booking_time',
        ]

        widgets = {

            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),

            'mobile_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter mobile number'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'service': forms.Select(attrs={
                'class': 'form-control'
            }),

            'booking_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'booking_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
        }

    def clean_booking_date(self):
        date = self.cleaned_data['booking_date']

        if date < timezone.localdate():
            raise forms.ValidationError(
                "Please select today or a future date."
            )

        return date