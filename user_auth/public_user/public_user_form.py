from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from user_auth.models import PublicUser,UserRole
from django.contrib.auth.hashers import make_password
import re 
from django.contrib.auth import authenticate, get_user_model  


User = get_user_model()

class PublicUserRegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control border-dashed",
                "id": "password-field"
            }
        ),
        label="Password"
    ) 
    class Meta:
        model = PublicUser
        fields = ["full_name", "phone", "user_role", "terms_and_conditions"]

        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Full Name"}),
            "phone": forms.NumberInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Mobile Number"}),
            "user_role": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "terms_and_conditions": forms.CheckboxInput(attrs={"class": "form-check-input shadow"}),
        } 
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['full_name'].required = True
        self.fields['phone'].required = True
        self.fields['user_role'].required = True
        self.fields['terms_and_conditions'].required = True 
    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        if phone: 
            phone_digits = re.sub(r'\D', '', phone) 
            if len(phone_digits) != 10:
                raise forms.ValidationError("Mobile number must be exactly 10 digits.") 
            if phone_digits[0] in ['0', '1']:
                raise forms.ValidationError("Mobile number must start with a valid digit (2-9).") 
            if User.objects.filter(username=phone_digits).exists():
                raise forms.ValidationError("This account already exists with this mobile number.")

            return phone_digits
        return phone

    def save(self, commit=True):
        phone = self.cleaned_data.get("phone")
        password = self.cleaned_data.get("password")
        user = User(
            username=phone,
            password=make_password(password)
        )
        if commit:
            user.save() 
        public_user = super().save(commit=False)
        public_user.user = user
        if commit:
            public_user.save()

        return public_user

class PublicUserLoginForm(forms.Form):
    phone = forms.CharField(
        widget=forms.NumberInput(attrs={
            "class": "form-control border-dashed shadow", 
            "placeholder": "Mobile Number"
        }),
        label="Mobile Number",
        required=True
    )
    
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control border-dashed shadow",
            "placeholder": "Password",
            "id": "password-field"
        }),
        label="Password",
        required=True
    )

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        if phone:
            phone_digits = re.sub(r'\D', '', phone)
            if len(phone_digits) != 10:
                raise forms.ValidationError("Mobile number must be exactly 10 digits.")
            if phone_digits[0] in ['0', '1']:
                raise forms.ValidationError("Mobile number must start with 2-9.")
            return phone_digits
        return phone

    def clean(self):
        cleaned_data = super().clean()
        phone = cleaned_data.get("phone")
        password = cleaned_data.get("password")

        if phone and password:
            try:
                public_user = PublicUser.objects.get(phone=phone)
            except PublicUser.DoesNotExist:
                raise forms.ValidationError("No account found with this mobile number.")

            # get linked Django user
            user = public_user.user  

            auth_user = authenticate(username=user.username, password=password)
            if auth_user is None:
                raise forms.ValidationError("Phone number and password do not match.")

        return cleaned_data


class PublicUserProfileForm(forms.ModelForm):
    class Meta:
        model = PublicUser
        fields = ["full_name", "phone", "user_role", "terms_and_conditions", "profile_photo", "whatsapp_contact", "place", "post", "pincode", "address", "landmark", "land_name", "country", "state", "district", "taluk", "panchayat_or_municipality_or_corporation"]

        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Full Name"}),
            "phone": forms.NumberInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Mobile Number"}),
            "user_role": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "terms_and_conditions": forms.CheckboxInput(attrs={"class": "form-check-input shadow"}),
            "profile_photo": forms.FileInput(attrs={"class": "form-control border-dashed shadow"}),
            "whatsapp_contact": forms.NumberInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "WhatsApp Contact"}),
            "place": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Place"}),
            "post": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Post"}),
            "pincode": forms.NumberInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Pincode"}),
            "address": forms.Textarea(attrs={"class": "form-control border-dashed shadow", "placeholder": "Address"}),
            "landmark": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Landmark"}),
            "land_name": forms.TextInput(attrs={"class": "form-control border-dashed shadow", "placeholder": "Land Name"}),
            "country": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "state": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "district": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "taluk": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
            "panchayat_or_municipality_or_corporation": forms.Select(attrs={"class": "form-control border-dashed shadow"}),
        }