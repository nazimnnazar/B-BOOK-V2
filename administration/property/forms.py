from django import forms
from django.forms import ModelForm, formset_factory
from Property.models import Property
from django_select2.forms import Select2MultipleWidget  

# List of boolean fields in Property model for which we want to use a ChoiceField (Yes/No)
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
    'wifi',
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

class PropertyForm(ModelForm): 
    def __new__(cls, *args, **kwargs): 
        new_class = super().__new__(cls) 
        for field_name in BOOLEAN_FIELDS_AS_CHOICE:
            if not hasattr(new_class, field_name):
                setattr(
                    new_class,
                    field_name,
                    forms.ChoiceField(
                        choices=BOOLEAN_CHOICES,
                        widget=forms.Select(attrs={'class': 'form-select shadow-sm form-floating'}),
                        required=False,
                        label=field_name.replace('_', ' ').capitalize().replace('property ', '').replace('building ', 'Building ').replace('has ', 'Has ').replace('is ', 'Is ').replace('cb_', 'CB ').replace('wifi', 'WiFi').replace('tv', 'TV')
                    )
                )
        return new_class
    class Meta:
        model = Property
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control shadow-sm form-floating', 'rows': 3}),
            'address': forms.Textarea(attrs={'class': 'form-control shadow-sm form-floating', 'rows': 3}),
            'remarks': forms.Textarea(attrs={'class': 'form-control shadow-sm form-floating', 'rows': 3}),
            'created_at': forms.DateTimeInput(attrs={'class': 'form-control shadow-sm form-floating', 'type': 'datetime-local'}),
            'updated_at': forms.DateTimeInput(attrs={'class': 'form-control shadow-sm form-floating', 'type': 'datetime-local'}),
            'deleted_at': forms.DateTimeInput(attrs={'class': 'form-control shadow-sm form-floating', 'type': 'datetime-local'}),
            'scope_of_land': forms.SelectMultiple(attrs={'class': 'form-select shadow-sm form-floating', 'multiple': True}),
            'types_of_soil': forms.SelectMultiple(attrs={'class': 'form-select shadow-sm form-floating', 'multiple': True}), 
            'indication': Select2MultipleWidget(attrs={'class': 'js-select form-select shadow-sm form-floating'}),
            'referral_user': forms.SelectMultiple(attrs={'class': 'form-select shadow-sm form-floating', 'multiple': True}),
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
                field.widget.attrs.update({'class': 'form-select shadow-sm form-floating', 'multiple': True})
            elif isinstance(field.widget, forms.Select): 
                if 'class' not in field.widget.attrs:
                    field.widget.attrs.update({'class': 'form-select shadow-sm form-floating'})
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input shadow-sm form-floating'})
            else:
                field.widget.attrs.update({'class': 'form-control shadow-sm form-floating'})  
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