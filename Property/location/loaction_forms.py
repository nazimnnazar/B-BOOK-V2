from django import forms
from .location_models import Country, State, District, Taluk, PanchayatOrMunicipalityOrCorporation

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control shadow-lg", "placeholder": "Enter country name"})
        }

class StateForm(forms.ModelForm):
    class Meta:
        model = State
        fields = ["country", "name"]
        widgets = {
            "country": forms.Select(attrs={"class": "form-control shadow-lg"}),
            "name": forms.TextInput(attrs={"class": "form-control shadow-lg", "placeholder": "Enter state name"})
        }

class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = ["state", "name"]
        widgets = {
            "state": forms.Select(attrs={"class": "form-control shadow-lg"}),
            "name": forms.TextInput(attrs={"class": "form-control shadow-lg", "placeholder": "Enter district name"})
        }

class TalukForm(forms.ModelForm):
    class Meta:
        model = Taluk
        fields = ["district", "name"]
        widgets = {
            "district": forms.Select(attrs={"class": "form-control shadow-lg"}),
            "name": forms.TextInput(attrs={"class": "form-control shadow-lg", "placeholder": "Enter taluk name"})
        }

class PanchayatForm(forms.ModelForm):
    class Meta:
        model = PanchayatOrMunicipalityOrCorporation
        fields = ["taluk", "name"]
        widgets = {
            "taluk": forms.Select(attrs={"class": "form-control shadow-lg"}),
            "name": forms.TextInput(attrs={"class": "form-control shadow-lg", "placeholder": "Enter name"})
        }
