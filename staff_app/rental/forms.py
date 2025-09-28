from django import forms
from Property.models import RentalProperty
BOOLEAN_CHOICES = ((True, 'Yes'), (False, 'No'))

class StaffRentalPropertyForm(forms.ModelForm): 
    is_rent_negotiable = forms.TypedChoiceField(
        label="Is Rent Negotiable?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    utilities_included = forms.TypedChoiceField(
        label="Are Utilities Included?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    electricity_bill_included = forms.TypedChoiceField(
        label="Electricity Bill Included?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    water_bill_included = forms.TypedChoiceField(
        label="Water Bill Included?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    internet_included = forms.TypedChoiceField(
        label="Internet Included?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )
    cleaning_included = forms.TypedChoiceField(
        label="Cleaning Included?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    pets_allowed = forms.TypedChoiceField(
        label="Pets Allowed?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    smoking_allowed = forms.TypedChoiceField(
        label="Smoking Allowed?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    events_allowed = forms.TypedChoiceField(
        label="Events Allowed?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    cooking_allowed = forms.TypedChoiceField(
        label="Cooking Allowed?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=True,
        required=False,
    ) 

    hall = forms.TypedChoiceField(
        label="Hall Available?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    dining_hall = forms.TypedChoiceField(
        label="Dining Hall Available?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    parking_available = forms.TypedChoiceField(
        label="Parking Available?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )
    wifi = forms.TypedChoiceField(
        label="Wi-Fi Available?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    is_available_for_sharing = forms.TypedChoiceField(
        label="Is Available for Sharing?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )
    # ✅ Add these new fields below:
    reception_area = forms.TypedChoiceField(
        label="Reception Area?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    pantry = forms.TypedChoiceField(
        label="Pantry Available?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    server_room = forms.TypedChoiceField(
        label="Server Room?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    cafeteria = forms.TypedChoiceField(
        label="Cafeteria?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    storage_area = forms.TypedChoiceField(
        label="Storage Area?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    road_facing = forms.TypedChoiceField(
        label="Road Facing?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    corner_property = forms.TypedChoiceField(
        label="Corner Property?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    fire_safety = forms.TypedChoiceField(
        label="Fire Safety Measures?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    goods_lift = forms.TypedChoiceField(
        label="Goods Lift?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    power_backup = forms.TypedChoiceField(
        label="Power Backup?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    banquet_hall = forms.TypedChoiceField(
        label="Banquet Hall?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    swimming_pool = forms.TypedChoiceField(
        label="Swimming Pool?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )

    restaurant_in_hotel = forms.TypedChoiceField(
        label="Restaurant in Hotel?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input', 'style': 'margin-right: 5px;'}),
        initial=False,
        required=False,
    )
    class Meta:
        model = RentalProperty
        fields = '__all__'
        widgets = {
            # Date
            'available_from': forms.DateInput(attrs={'type': 'date', 'class': 'form-control border-dashed shadow-lg'}),

            # Text Inputs
            'title': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            'place': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'post': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}), 
            'pincode': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'landmark': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'land_name': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # Textareas
            'description': forms.Textarea(attrs={'class': 'form-control border-dashed shadow-lg', 'rows': 3}),
            'address': forms.Textarea(attrs={'class': 'form-control border-dashed shadow-lg', 'rows': 2}),
            'remarks': forms.Textarea(attrs={'class': 'form-control border-dashed shadow-lg', 'rows': 2}),

            # Dropdowns & Choices
            'land_category_type': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'residential_building_type': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'commercial_building_type': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'furnishing': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'preferred_tenant_type': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'rental_type': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'referral_by': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'approvals': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'status': forms.Select(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # Numbers
            'rent_amount': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'security_deposit': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'maintenance_charges': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'lease_duration_months': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # URLs
            'youtube_video_link': forms.URLInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # Image Uploads
            'property_image': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'property_image_1': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'property_image_2': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'property_image_3': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'property_image_4': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'property_image_5': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'interior_image': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'interior_image_1': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'interior_image_2': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'exterior_image': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'exterior_image_1': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'exterior_image_2': forms.ClearableFileInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # Owner details
            'owner_full_name': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_phone': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_whatsapp_number': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_email': forms.EmailInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_address': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_home_name': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_place': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_post': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_panchayat_or_municipality_or_corporation': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_taluk': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_district': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_state': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_country': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_location': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_via': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_pincode': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_authorized_delegated_name': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'owner_authorized_delegated_contact_number': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),

            # Referral
            'referral_person_name': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
            'referral_person_contact_number': forms.TextInput(attrs={'class': 'form-control border-dashed shadow-lg'}),
        }

    def __init__(self, *args, **kwargs):
        super(StaffRentalPropertyForm, self).__init__(*args, **kwargs)
        # Add consistent class to all fields not manually handled
        for field_name, field in self.fields.items():
            if not isinstance(field.widget, (forms.FileInput, forms.CheckboxInput, forms.RadioSelect)):
                field.widget.attrs.setdefault('class', 'form-control border-dashed shadow-lg')
