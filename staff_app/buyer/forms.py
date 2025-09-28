from django import forms
from Buyer.models import BuyerEnquiry

BOOLEAN_CHOICES = (
    (True, 'Yes'),
    (False, 'No'),
)

class StaffBuyerEnquiryForm(forms.ModelForm):
    # Boolean fields as radio buttons
    land_category = forms.TypedChoiceField(
        label="Interested in Land?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    residential_building = forms.TypedChoiceField(
        label="Interested in Residential Property?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    commercial_building = forms.TypedChoiceField(
        label="Interested in Commercial Property?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    is_verified = forms.TypedChoiceField(
        label="Verified?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    is_active = forms.TypedChoiceField(
        label="Is Active?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    is_deleted = forms.TypedChoiceField(
        label="Is Deleted?",
        choices=BOOLEAN_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=False
    )
    

    class Meta:
        model = BuyerEnquiry
        fields = "__all__"  
        exclude = ['approvals']   # hide it completely from the form



    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Apply floating label classes to all widgets
        for field_name, field in self.fields.items():
            widget = field.widget

            if isinstance(widget, forms.Textarea):
                widget.attrs.update({'class': 'form-control', 'rows': 3, 'placeholder': field.label})
            elif isinstance(widget, forms.SelectMultiple):
                widget.attrs.update({'class': 'form-select', 'multiple': True})
            elif isinstance(widget, forms.Select):
                widget.attrs.update({'class': 'form-select'})
            elif isinstance(widget, forms.CheckboxInput):
                widget.attrs.update({'class': 'form-check-input'})
            else:
                # Default for inputs (text, number, email, date, etc.)
                widget.attrs.update({'class': 'form-control', 'placeholder': field.label})