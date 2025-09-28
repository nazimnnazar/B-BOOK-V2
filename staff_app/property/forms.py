from django import forms
from django.forms import inlineformset_factory
from django.forms import ModelForm, formset_factory
from Property.models import *
from django_select2.forms import Select2MultipleWidget  

BOOLEAN_FIELDS_AS_CHOICE = [
    'property_price_negotiable',
    'residential_building',
    'commercial_building',
    'industrial_property',
    'institutional_property',
    'special_purpose_property',
    'dining_hall',
    'hall',
    'parking_available',
    'has_garden',
    'has_swimming_pool',
    'has_playground',
    'has_power_backup',
    'furnished_details_available', 
    'cafeteria_available',
    'reception_area',
    'storage_room',
    'break_out_area',
    'swimming_pool',
    'gym_fitness_center',
    'spa_wellness_center',
    'room_service',
    'conference_facility',
    'laundry_service',
    'valet_parking',
    'airport_shuttle',
    'pets_allowed',
    'has_parking',
    'elevator_available',
    'has_security',
    'power_backup',
    'fire_safety',
    'internet_connectivity',
    'ready_for_part_sale',
    'exchange_cash_part',
    'exchange_property_part',
    'hide_property',
    'is_active',
    'is_deleted',
]

BOOLEAN_CHOICES = [
    ('', '---------'),
    ('True', 'Yes'),
    ('False', 'No'),
]

class StaffPropertyForm(ModelForm): 
    def __new__(cls, *args, **kwargs): 
        new_class = super().__new__(cls) 
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if not hasattr(new_class, field_name):
                setattr(
                    new_class,
                    field_name,
                    forms.ChoiceField(
                        choices=BOOLEAN_CHOICES,
                        widget=forms.Select(attrs={'class': 'form-select'}),
                        required=False,
                        label=field_name.replace('_', ' ').capitalize().replace('property ', '').replace('building ', 'Building ').replace('has ', 'Has ').replace('is ', 'Is ').replace('cb_', 'CB ').replace('wifi', 'WiFi').replace('tv', 'TV')
                    )
                )
        return new_class
    class Meta:
        model = Property
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'created_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'updated_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'deleted_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'scope_of_land': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}),
            'types_of_soil': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}), 
            'indication': Select2MultipleWidget(attrs={'class': 'js-select form-select'}),
            'referral_user': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs) 
        instance = kwargs.get('instance', None)
        initial = kwargs.get('initial', {}) 
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if field_name in self.fields: 
                value = None
                if instance is not None:
                    value = getattr(instance, field_name, None)
                elif field_name in initial:
                    value = initial[field_name]
                if value is not None:
                    self.fields[field_name].initial = 'True' if value else 'False' 
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.SelectMultiple):
                field.widget.attrs.update({'class': 'form-select', 'multiple': True})
            elif isinstance(field.widget, forms.Select): 
                if 'class' not in field.widget.attrs:
                    field.widget.attrs.update({'class': 'form-select'})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})  
    def _clean_boolean_choice(self, field_name):
        value = self.cleaned_data.get(field_name)
        if value in [True, 'True', '1', 1]:
            return True
        elif value in [False, 'False', '0', 0]:
            return False
        return None 
    def clean(self):
        cleaned_data = super().clean()
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if field_name in self.fields:
                cleaned_data[field_name] = self._clean_boolean_choice(field_name)
        return cleaned_data


class StaffPropertyEditForm(ModelForm):
    class Meta:
        model = Property
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'created_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'updated_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'deleted_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'scope_of_land': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}),
            'types_of_soil': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}),
            'indication': Select2MultipleWidget(attrs={'class': 'js-select form-select'}),
            'referral_user': forms.SelectMultiple(attrs={'class': 'form-select', 'multiple': True}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        instance = kwargs.get('instance', None)
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if field_name in self.fields and instance:
                value = getattr(instance, field_name, None)
                if value is not None:
                    self.fields[field_name].initial = 'True' if value else 'False'
                self.fields[field_name].widget.attrs.update({'class': 'form-select'})

        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.SelectMultiple):
                field.widget.attrs.update({'class': 'form-select', 'multiple': True})
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'form-select'})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})

        # Preserve public_user (ForeignKey)
        if instance and instance.pk:
            self._original_public_user = instance.public_user

    def _clean_boolean_choice(self, field_name):
        value = self.cleaned_data.get(field_name)
        if value in [True, 'True', '1', 1]:
            return True
        elif value in [False, 'False', '0', 0]:
            return False
        return None

    def clean(self):
        cleaned_data = super().clean()
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if field_name in self.fields:
                cleaned_data[field_name] = self._clean_boolean_choice(field_name)
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        # Preserve public_user if field not changed
        if hasattr(self, '_original_public_user'):
            if 'public_user' not in self.cleaned_data or not self.cleaned_data['public_user']:
                instance.public_user = self._original_public_user

        if commit:
            instance.save()
            self.save_m2m()
        return instance 
 
 

PropertyImageFormSet = inlineformset_factory(
    Property, PropertyImage, fields="__all__", extra=1, can_delete=True
)
# -------------------- Nearby Town Form --------------------
class PropertyNearbyTownForm(forms.ModelForm):
    class Meta:
        model = PropertyNearbyTown
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'distance_km': forms.NumberInput(attrs={'class': 'form-control'}),
        }

# -------------------- Inline Formset --------------------
PropertyNearbyTownFormSet = inlineformset_factory(
    Property,
    PropertyNearbyTown,
    form=PropertyNearbyTownForm, 
    fields='__all__',
    extra=1,
    can_delete=True
)
class PropertyNearbyBusStopForm(forms.ModelForm):
    class Meta:
        model = PropertyNearbyBusStop
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'distance_km': forms.NumberInput(attrs={'class': 'form-control'}),
        }


# Formset for Nearby Bus Stops
PropertyNearbyBusStopFormSet = inlineformset_factory(
    Property,
    PropertyNearbyBusStop,
    form=PropertyNearbyBusStopForm, 
    fields=('name', 'distance_km'),
    extra=1,
    can_delete=True
)

# Amenities Form
class PropertyAmenitiesForm(forms.ModelForm):
    class Meta:
        model = PropertyAmenities
        fields = ['within_2_km_radius', 'within_5_km_radius', 'within_10_km_radius']
        exclude = ['property']  # exclude the property field

        widgets = {
            'within_2_km_radius': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'within_5_km_radius': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'within_10_km_radius': forms.SelectMultiple(attrs={'class': 'form-select'}),
        }
 
class PropertyMoreDetailsForm(forms.ModelForm):
    class Meta:
        model = PropertyMoreDetails
        exclude = ['property']  # property assigned in view
        widgets = {
            # Text fields
            'ward_name': forms.TextInput(attrs={'class': 'form-control'}),
            'ward_no': forms.TextInput(attrs={'class': 'form-control'}),

            'town_form': forms.TextInput(attrs={'class': 'form-control'}),
            'town_to': forms.TextInput(attrs={'class': 'form-control'}),
            'town_name': forms.TextInput(attrs={'class': 'form-control'}),
            'town_radius': forms.TextInput(attrs={'class': 'form-control'}),

            # ManyToMany fields
            'water_source': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'electricity_source': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'view_point': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'types_of_soil': forms.SelectMultiple(attrs={'class': 'form-select'}),

            # Text fields for view
            'view_distance': forms.TextInput(attrs={'class': 'form-control'}),
            'view_radius': forms.TextInput(attrs={'class': 'form-control'}),

            # Boolean fields
            'ready_for_part_sale': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'exchange_cash_part': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'exchange_property_part': forms.CheckboxInput(attrs={'class': 'form-check-input'}),

            # Other text fields
            'upcomming_project_name': forms.TextInput(attrs={'class': 'form-control'}),
            'current_sources_of_income': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def has_data(self):
        """Return True if any field has a value"""
        for field in self.cleaned_data:
            value = self.cleaned_data[field]
            if value:
                if isinstance(value, (list, models.QuerySet)):
                    if len(value) > 0:
                        return True
                else:
                    return True
        return False
 
# -------------------- Ownership Form --------------------
class OwnershipForm(forms.ModelForm):
    class Meta:
        model = Ownership
        exclude = ['property']  # property assigned in view
        widgets = {
            field.name: forms.TextInput(attrs={'class': 'form-control'})
            for field in model._meta.get_fields()
            if field.name != 'property' and field.concrete and not field.many_to_many
        }

    def has_data(self):
        """Check if any field has data"""
        for field in self.cleaned_data:
            value = self.cleaned_data[field]
            if value:
                return True
        return False