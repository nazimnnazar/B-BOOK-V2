from django.db import models
from Property.property_models.main_models import * 
from Property.property_models.land_models import *
from user_auth.models import Administration, StaffCoordinator, PublicUser
from django.contrib.auth.models import User
from Property.location.location_models import *
from Property.rental_models import RentalProperty
from Property.combo_property_models import ComboProperty
from Property.models import Property
from user_auth.models import Buyer

class BuyerEnquiry(models.Model):
    # --------- User Relations ---------
    administration = models.ForeignKey(
        Administration,
        on_delete=models.CASCADE,
        related_name="buyer_enquiry",
        null=True, blank=True
    )
    staff_coordinator = models.ForeignKey(
        StaffCoordinator,
        on_delete=models.CASCADE,
        related_name="buyer_enquiry",
        null=True, blank=True
    )
    public_user = models.ForeignKey(
        PublicUser,
        on_delete=models.CASCADE,
        related_name="buyer_enquiry",
        null=True, blank=True
    )
    # Enquiry Type
    ENQUIRY_PURPOSE_CHOICES = [
        ('BUY', 'Buy Property'),
        ('RENT', 'Rent Property'),
        ('LEASE', 'Lease Property'),
    ]

    enquiry_purpose = models.CharField(
        max_length=5,
        choices=ENQUIRY_PURPOSE_CHOICES,
        default='BUY',
        verbose_name="Purpose of Enquiry"
    )
    
    # ========== Property Type Section ==========
    # Land Details
    land_category = models.BooleanField(default=False, verbose_name="Interested in Land")
    class LandCategory(models.TextChoices):
        AGRICULTURAL = 'AGR', 'Agricultural Land'
        INDUSTRIAL = 'IND', 'Industrial Land'
        RESIDENTIAL = 'RES', 'Residential Land'
        COMMERCIAL = 'COM', 'Commercial Land'
        VACANT_LAND = 'VAC', 'Vacant Land'
        SPECIAL_PURPOSE = 'SPE', 'Special Purpose Land'
        OTHER = 'OTH', 'Other'
    
    land_category_type = models.CharField(
        max_length=3,
        choices=LandCategory.choices,
        blank=True,
        null=True,
        verbose_name="Land Type"
    ) 
    types_of_land = models.ManyToManyField(TypesOfLand, blank=True, verbose_name="Types of Land")
    scope_of_land = models.ManyToManyField(ScopeOfLand, blank=True, verbose_name="Scope of Land")
    
    # Residential Building Details
    residential_building = models.BooleanField(default=False, verbose_name="Interested in Residential Property")
    class ResidentialBuildingType(models.TextChoices):
        INDEPENDENT_HOUSE = 'IND', 'Independent House/Villa'
        APARTMENT_FLAT = 'APT', 'Apartment/Flat'
        DUPLEX_TRIPLEX = 'DUP', 'Duplex/Triplex House'
        ROW_HOUSE = 'ROW', 'Row House'
        STUDIO_APARTMENT = 'STU', 'Studio Apartment' 
        PG_HOSTEL = 'PGH', 'PG/Hostel'
        OTHER = 'OTH', 'Other'
    
    residential_building_type = models.CharField(
        max_length=3,
        choices=ResidentialBuildingType.choices,
        blank=True,
        null=True,
        verbose_name="Residential Property Type"
    ) 
    
    # Residential Specific Details
    bhk = models.CharField(
        max_length=10,
        choices=[
            ('1 BHK', '1 BHK'),
            ('2 BHK', '2 BHK'),
            ('3 BHK', '3 BHK'),
            ('4 BHK', '4 BHK'),
            ('5 BHK', '5 BHK'),
            ('6 BHK', '6 BHK'),
            ('6+ BHK', '6+ BHK'),
        ],
        blank=True,
        null=True,
        verbose_name="BHK Layout"
    )
    bedrooms = models.PositiveIntegerField(null=True, blank=True)
    bathrooms = models.PositiveIntegerField(null=True, blank=True)
    kitchens = models.PositiveIntegerField(null=True, blank=True)
    
    FURNISHING_CHOICES = [
        ('furnished', 'Furnished'),
        ('semi-furnished', 'Semi-Furnished'),
        ('unfurnished', 'Unfurnished'),
    ]
    furnishing = models.CharField(
        max_length=20, 
        choices=FURNISHING_CHOICES,
        default='unfurnished', 
        null=True,
        blank=True,
        verbose_name="Furnishing Type"
    ) 
    
    # Commercial Building Details
    commercial_building = models.BooleanField(default=False, verbose_name="Interested in Commercial Property")
    
    class CommercialBuildingType(models.TextChoices):
        OFFICE_SPACE = 'OFF', 'Office Space'
        SHOPS_SHOWROOMS = 'SHO', 'Shops/Showrooms'
        SHOPPING_MALLS = 'MAL', 'Shopping Malls'
        CO_WORKING_SPACES = 'COW', 'Co-working Spaces'
        WAREHOUSES_GODOWNS = 'WAR', 'Warehouses/Godowns'
        HOTELS_RESORTS = 'HOT', 'Hotels/Resorts' 
        OTHER = 'OTH', 'Other'
    
    commercial_building_type = models.CharField(
        max_length=3,
        choices=CommercialBuildingType.choices,
        blank=True,
        null=True,
        verbose_name="Commercial Property Type"
    )
    
    # ========== Property Measurement Section ==========
    cent = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    acre = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    hectare = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    ares = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    square_feet = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    square_meter = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    square_yard = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    square_mile = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    road_width_feet = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    road_width_meter = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=True, blank=True)
    
    # ========== Location Details Section ==========
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    # Foreign key references using string references to avoid loading issues
    country = models.ForeignKey("Property.Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_enquiry_addresses")
    state = models.ForeignKey("Property.State", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_enquiry_addresses")
    district = models.ForeignKey("Property.District", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_enquiry_addresses")
    taluk = models.ForeignKey("Property.Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_enquiry_addresses")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "Property.PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="buyer_enquiry_addresses"
    )

    
    # Additional Location Details
    ward_name = models.CharField(max_length=100, null=True, blank=True)
    ward_no = models.CharField(max_length=100, null=True, blank=True)
    town_form = models.CharField(max_length=100, null=True, blank=True, verbose_name="Town From")
    town_to = models.CharField(max_length=100, null=True, blank=True, verbose_name="Town To")
    town_name = models.CharField(max_length=100, null=True, blank=True)
    town_radius = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True,
        verbose_name="Radius from Town Center (km)"
    )
    view_point = models.ManyToManyField(ViewPoint, blank=True)
    
    # ========== Buyer Information Section ==========
    buyer_full_name = models.CharField(max_length=100, null=True, blank=True, verbose_name="Full Name")
    buyer_phone = models.CharField(max_length=10, null=True, blank=True, verbose_name="Phone Number")
    buyer_whatsapp_number = models.CharField(
        max_length=10, 
        null=True, 
        blank=True,
        verbose_name="WhatsApp Number"
    )
    buyer_email = models.EmailField(max_length=100, null=True, blank=True, verbose_name="Email Address")
    buyer_address = models.TextField(null=True, blank=True, verbose_name="Current Address")
    buyer_home_name = models.CharField(max_length=100, null=True, blank=True, verbose_name="Residence Name")
    buyer_place = models.CharField(max_length=100, null=True, blank=True, verbose_name="Current Location")
    
    # ========== Additional Fields ==========
    budget_min = models.DecimalField(
        max_digits=15, 
        decimal_places=2, 
        null=True, 
        blank=True,
        verbose_name="Minimum Budget"
    )
    budget_max = models.DecimalField(
        max_digits=15, 
        decimal_places=2, 
        null=True, 
        blank=True,
        verbose_name="Maximum Budget"
    )
    PREFERRED_CONTACT_TIME_CHOICES = [
        ('MORNING', 'Morning 08:00 AM – 11:00 AM'),
        ('AFTERNOON', 'Afternoon 11:00 AM – 03:00 PM'),
        ('EVENING', 'Evening 03:00 PM – 07:00 PM'),
        ('NIGHT', 'Night 07:00 PM – 08:00 AM'),
    ]
    preferred_contact_time = models.CharField(
        max_length=20,
        choices=PREFERRED_CONTACT_TIME_CHOICES,
        null=True,
        blank=True,
        verbose_name="Preferred Contact Time"
    )
    # --------------÷
    requirements = models.TextField(
        null=True,
        blank=True,
        verbose_name="Requirements"
    )
    additional_requirements = models.TextField(
        null=True,
        blank=True,
        verbose_name="Additional Requirements"
    )
    # --------------
    # Referal By 
    referral_person_name = models.CharField(max_length=100, null=True, blank=True)
    referral_person_contact_number = models.CharField(max_length=100, null=True, blank=True)
    REFERRAL_BY_CHOICES = [
        ('BUILDER', 'Builder'),
        ('AGENT', 'Agent'),
        ('OWNER', 'Owner'),
        ('REFERAL', 'Referal'),
        ('DEALER', 'Dealer'),
        ('INFORMER', 'Informer'),
        ('ADVERTISEMENT', 'Advertisement'),
        ('OTHER', 'Other'),
    ]
    referral_by = models.CharField(max_length=20, choices=REFERRAL_BY_CHOICES, null=True, blank=True)
    # ----OR---Referral By---
    referral_user = models.ManyToManyField(User,related_name='buyer_as_referral',blank=True)

    enquiry_date = models.DateTimeField(auto_now_add=True, verbose_name="Enquiry Date",null=True, blank=True)
    is_verified = models.BooleanField(default=False, verbose_name="Verified Enquiry",null=True, blank=True)
    approvals = models.CharField(
        max_length=100, 
        choices=[
            ('APPROVED', 'Approved'), 
            ('NOT_APPROVED', 'Not Approved'),
            ('DELETED', 'Deleted'),
            ('VERIFICATION_PENDING', 'Verification Pending')
        ], 
        default='APPROVED'
    )
    updated_at = models.DateTimeField(auto_now=True) 

    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True) 
    
    remarks = models.TextField(null=True, blank=True)  
  
class BuyerPropertyInterest(models.Model):
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, related_name='property_intrest',null=True, blank=True)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_intrest',null=True, blank=True)
    rental_property = models.ForeignKey(RentalProperty, on_delete=models.CASCADE, related_name='property_intrest', null=True, blank=True)
    interest_date = models.DateTimeField(auto_now_add=True, verbose_name="Interest Date")
    # Staff-Side Fields
    is_verified = models.BooleanField(default=False, verbose_name="Verified Interest")
    approvals = models.CharField(
        max_length=50,
        choices=[
            ('APPROVED', 'Approved'),
            ('NOT_APPROVED', 'Not Approved'),
            ('DELETED', 'Deleted'),
            ('PENDING', 'Verification Pending')
        ],
        default='PENDING'
    )
    remarks = models.TextField(null=True, blank=True)

    # Audit Fields
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        if self.property:
            return f"{self.buyer} → {self.property}"
        elif self.rental_property:
            return f"{self.buyer} → {self.rental_property}"
        return f"Interest #{self.id}"

# -----------------------
# BuyerLike model
# -----------------------
class BuyerLike(models.Model):
    """
    When a buyer 'likes' or marks interest. If `interested=True`, a related enquiry
    will be auto-created (see post_save handler below).
    """
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, related_name="likes")
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_like',null=True, blank=True)
    rental_property = models.ForeignKey(RentalProperty, on_delete=models.CASCADE, related_name='property_like',null=True, blank=True)
    combo_property = models.ForeignKey(ComboProperty, on_delete=models.CASCADE, related_name='property_like',null=True, blank=True)
    liked = models.BooleanField(default=False)         # simple 'like' flag
    interested = models.BooleanField(default=False)    # if buyer marks 'interested'
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("buyer", "property")
        unique_together = ("buyer", "rental_property")
        unique_together = ("buyer", "combo_property")
        ordering = ["-updated_at"]

    def __str__(self):
        if self.property:
            return f"Like({self.buyer.phone}, property={self.property}, interested={self.interested})"
        elif self.rental_property:
            return f"Like({self.buyer.phone}, rental_property={self.rental_property}, interested={self.interested})"
        elif self.combo_property:
            return f"Like({self.buyer.phone}, combo_property={self.combo_property}, interested={self.interested})"
        return f"Like({self.buyer.phone}, interested={self.interested})"