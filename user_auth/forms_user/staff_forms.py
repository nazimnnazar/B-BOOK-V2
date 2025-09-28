from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from user_auth.models import StaffCoordinator

class StaffRegisterForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField(required=False)
    class Meta:
        model = StaffCoordinator
        fields = [
            'full_name', 'gender', 'date_of_birth', 'profile_photo',
            'email', 'phone', 'emergency_contact', 'place', 'post',
            'pincode', 'address', 'landmark', 'land_name', 'country',
            'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'permitted_panchayats', 'job_title', 'department', 'status'
        ]
    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
            email=self.cleaned_data.get("email", "")
        )
        staff_coordinator = super().save(commit=False)
        staff_coordinator.user = user
        if commit:
            staff_coordinator.save()
        return staff_coordinator
    
class StaffLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username or Phone",
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'email@address.com',
            'aria-label': 'email@address.com',
            'required': True,
            'tabindex': '1'
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': '8+ characters required',
            'aria-label': '8+ characters required',
            'required': True,
            'minlength': '8'
        })
    )
