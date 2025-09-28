from django import forms
from django.contrib.auth.models import User
from user_auth.models import StaffCoordinator
from Property.models import PanchayatOrMunicipalityOrCorporation, Country, State, District, Taluk

class StaffRegistrationForm(forms.ModelForm):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control', 
            'placeholder': ' ',
            'id': 'password-field'
        })
    )
    
    class Meta:
        model = StaffCoordinator
        fields = [
            'full_name', 'gender', 'date_of_birth', 'profile_photo',
            'email', 'phone', 'emergency_contact', 'place', 'post',
            'pincode', 'address', 'landmark', 'land_name', 'country',
            'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'permitted_panchayats', 'job_title', 'department', 'status'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'gender': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'placeholder': ' '}),
            'profile_photo': forms.FileInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'emergency_contact': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'place': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'post': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'pincode': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': ' '}),
            'landmark': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'land_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'country': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'state': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'district': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'taluk': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'panchayat_or_municipality_or_corporation': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
            'permitted_panchayats': forms.SelectMultiple(attrs={'class': 'form-control', 'placeholder': ' '}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' '}),
            'status': forms.Select(attrs={'class': 'form-control', 'placeholder': ' '}),
        }
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("This username is already taken.")
        return username
    
    def save(self, commit=True):
        # Create the User object first
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password']
        )
        
        # Create the StaffCoordinator object
        staff = super().save(commit=False)
        staff.user = user
        
        if commit:
            staff.save()
            self.save_m2m()  # Save many-to-many data if needed
        
        return staff