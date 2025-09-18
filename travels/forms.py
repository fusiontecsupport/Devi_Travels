from django import forms
from .models import Booking, ContactSubmission

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'mobile', 'email', 'pickup_location', 'destination', 
                 'pickup_date', 'pickup_time', 'vehicle_type', 'passengers', 'number_of_days', 'special_requests']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter mobile number'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
            'pickup_location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter pickup location'
            }),
            'destination': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter destination'
            }),
            'pickup_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'pickup_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'vehicle_type': forms.Select(attrs={
                'class': 'form-control'
            }, choices=[
                ('sedan', 'Sedan (Dzire, Etios)'),
                ('suv', 'SUV/MUV (Innova, KIA Carens)'),
                ('luxury', 'Luxury (Innova Crysta, Toyota Hycross)'),
                ('tempo', 'Tempo Traveller (12-17 Seater)'),
            ]),
            'passengers': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '52'
            }),
            'number_of_days': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '30',
                'placeholder': 'Number of days'
            }),
            'special_requests': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any special requirements or requests...'
            }),
        }


class ContactSubmissionForm(forms.ModelForm):
    class Meta:
        model = ContactSubmission
        fields = ['name', 'mobile', 'email', 'pickup_location', 'destination',
                  'pickup_date', 'pickup_time', 'vehicle_type', 'passengers', 'number_of_days', 'special_requests']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter mobile number'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email address'}),
            'pickup_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter pickup location'}),
            'destination': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter destination'}),
            'pickup_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'pickup_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'vehicle_type': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('sedan', 'Sedan (Dzire, Etios)'),
                ('suv', 'SUV/MUV (Innova, KIA Carens)'),
                ('luxury', 'Luxury (Innova Crysta, Toyota Hycross)'),
                ('tempo', 'Tempo Traveller (12-17 Seater)'),
            ]),
            'passengers': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '52'}),
            'number_of_days': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '30', 'placeholder': 'Number of days'}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any special requirements or requests...'})
        }
