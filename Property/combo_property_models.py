from django.db import models
from .property_models.main_models import *
from .property_models.land_models import *
from .location.location_models import *
from django.contrib.auth.models import User
from user_auth.models import Administration, StaffCoordinator, PublicUser

class ComboProperty(models.Model):
    administration = models.ForeignKey(
        Administration, 
        on_delete=models.CASCADE, 
        related_name='combo_properties', 
        null=True, 
        blank=True
    )
    staff_coordinator = models.ForeignKey(
        StaffCoordinator, 
        on_delete=models.CASCADE, 
        related_name='combo_properties', 
        null=True, 
        blank=True
    )
    public_user = models.ForeignKey(
        PublicUser, 
        on_delete=models.CASCADE, 
        related_name='combo_properties', 
        null=True, 
        blank=True
    )

    properties = models.ManyToManyField(
        "Property.Property",  
        related_name="combo_properties",
        blank=True
    )

    rental_properties = models.ManyToManyField(
        "Property.RentalProperty",  
        related_name="combo_properties",
        blank=True
    ) 

    # Pricing
    combo_price = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        null=True, 
        blank=True, 
        help_text="Total price for the combo property"
    )

    # Advanced Fields
    description = models.TextField(
        null=True, 
        blank=True, 
        help_text="Detailed description of the combo property"
    )     

    # Address fields (same as selling property)
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    country = models.ForeignKey(
        "Country", 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="combo_properties"
    )
    state = models.ForeignKey(
        "State", 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="combo_properties"
    )
    district = models.ForeignKey(
        "District", 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="combo_properties"
    )
    taluk = models.ForeignKey(
        "Taluk", 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="combo_properties"
    )
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="combo_properties"
    )

    # Status
    is_published = models.BooleanField(default=False)
    published_date = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def publish(self):
        """Publish combo and mark date"""
        self.is_published = True
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return f"ComboProperty ({self.properties.count()} properties, Price: {self.combo_price})"

    def total_properties(self):
        """Return the total number of properties in the combo"""
        return self.properties.count() + self.rental_properties.count()

    def is_combo_active(self):
        """Check if the combo is active based on publication status and date"""
        return self.is_published and (self.published_date is not None)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Combo Property"
        verbose_name_plural = "Combo Properties"