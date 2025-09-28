from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from user_auth.models import Administration

class AdministrationRegisterForm(forms.ModelForm):
    # User fields
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField(required=False)

    class Meta:
        model = Administration
        fields = [
            "full_name", "gender", "date_of_birth", "profile_photo",
            "phone", "secondary_phone",
            "place", "post", "pincode", "address", "landmark", "land_name",
            "country", "state", "district", "taluk", "panchayat_or_municipality_or_corporation",
            "designation", "department"
        ]

    def save(self, commit=True):
        # Create the User object first
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
            email=self.cleaned_data.get("email", "")
        )
        administration = super().save(commit=False)
        administration.user = user
        if commit:
            administration.save()
        return administration


class AdminLoginForm(AuthenticationForm):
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
