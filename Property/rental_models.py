from django.db import models
from .property_models.main_models import *
from .property_models.land_models import *
from Property.location.location_models import *
from django.contrib.auth.models import User
from user_auth.models import Administration, StaffCoordinator, PublicUser
from .property_models.amenities_models import *

class RentalProperty(models.Model): 
    # --------- User Relations ---------
    administration = models.ForeignKey(
        Administration,
        on_delete=models.CASCADE,
        related_name="rental_properties",
        null=True, blank=True
    )
    staff_coordinator = models.ForeignKey(
        StaffCoordinator,
        on_delete=models.CASCADE,
        related_name="rental_properties",
        null=True, blank=True
    )
    public_user = models.ForeignKey(
        PublicUser,
        on_delete=models.CASCADE,
        related_name="rental_properties",
        null=True, blank=True
    )
    # --------- Land Details ---------
    land_category = models.BooleanField(default=False)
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
    ) 
    types_of_land = models.ManyToManyField(TypesOfLand, blank=True)
    scope_of_land = models.ManyToManyField(ScopeOfLand, blank=True)
    
    # --------- Residential Building Details ---------
    residential_building = models.BooleanField(default=False)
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
    ) 
    # Residential Unit Details
    bhk = models.CharField(
        max_length=10,
        choices=[
            ('1 BHK', '1 BHK'),
            ('2 BHK', '2 BHK'),
            ('3 BHK', '3 BHK'),
            ('4 BHK', '4 BHK'),
            ('5 BHK', '5 BHK'),
            ('6 BHK', '6 BHK'),
        ],
        verbose_name="BHK Layout",
        null=True,
        blank=True
    ) 
    bedrooms = models.PositiveIntegerField(null=True, blank=True)
    bathrooms = models.PositiveIntegerField(null=True, blank=True)
    kitchens = models.PositiveIntegerField(null=True, blank=True)
    dining_hall = models.BooleanField(default=False, null=True, blank=True)
    hall = models.BooleanField(default=False, null=True, blank=True)
    living_rooms = models.PositiveIntegerField(null=True, blank=True)
    balconies = models.PositiveIntegerField(null=True, blank=True)  
    
    total_floors = models.PositiveIntegerField(null=True, blank=True) 
    parking_available = models.BooleanField(default=False, null=True, blank=True)
    
    # ------Amenities Details-----
    furnished_details_available = models.BooleanField(default=False, null=True,blank=True)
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
        blank=True
    ) 
    amenities = models.ManyToManyField(Amenity, blank=True, related_name="building_amenities")

    # fan = models.PositiveIntegerField(null=True,blank=True)
    # ac = models.PositiveIntegerField(null=True,blank=True)
    # fridge = models.PositiveIntegerField(null=True,blank=True)
    # washing_machine = models.PositiveIntegerField(null=True,blank=True)
    # microwave = models.PositiveIntegerField(null=True,blank=True)
    # water_purifier = models.PositiveIntegerField(null=True,blank=True)
    # bed = models.PositiveIntegerField(null=True,blank=True)
    # sofa = models.PositiveIntegerField(null=True,blank=True)
    # table = models.PositiveIntegerField(null=True,blank=True)
    # chair = models.PositiveIntegerField(null=True,blank=True)
    # dining_table = models.PositiveIntegerField(null=True,blank=True)
    # cupboard = models.PositiveIntegerField(null=True,blank=True) 
    # light = models.PositiveIntegerField(null=True,blank=True)
    # chimney = models.PositiveIntegerField(null=True,blank=True)
    # water_purifier = models.PositiveIntegerField(null=True,blank=True)
    # tv = models.PositiveIntegerField(null=True,blank=True) 
    # wifi = models.BooleanField(default=False, null=True,blank=True)

    # --------- Commercial Building Details ---------
    commercial_building = models.BooleanField(default=False)
    class CommercialBuildingType(models.TextChoices):
        OFFICE_SPACE = 'OFF', 'Office Space'
        RETAIL_SHOP = 'RET', 'Retail Shop'
        SHOWROOM = 'SHO', 'Showroom'
        SHOPPING_MALL = 'MAL', 'Shopping Mall'
        CO_WORKING_SPACE = 'COW', 'Co-working Space'
        WAREHOUSE_GODOWN = 'WAR', 'Warehouse/Godown'
        HOTEL_RESORT = 'HOT', 'Hotel/Resort' 
        RESTAURANT = 'RES', 'Restaurant' 
        OTHER = 'OTH', 'Other'
    commercial_building_type = models.CharField(
        max_length=3,
        choices=CommercialBuildingType.choices,
        blank=True,
        null=True,
    )  
    # --------- Rental Specific Fields ---------
    RENTAL_TYPE_CHOICES = [
        ('LONG_TERM', 'Long Term'),
        ('SHORT_TERM', 'Short Term'),
        ('DAILY', 'Daily'),
        ('MONTHLY', 'Monthly'),
        ('YEARLY', 'Yearly'),
    ]
    rental_type = models.CharField(
        max_length=20,
        choices=RENTAL_TYPE_CHOICES,
        default='MONTHLY',
        blank=True,
        null=True,
    )
    
    lease_duration_months = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Duration of lease in months"
    )
    
    available_from = models.DateField(
        null=True,
        blank=True,
        help_text="Date from which property is available for rent"
    )
    
    is_available_for_sharing = models.BooleanField(
        default=False,
        help_text="Is the property available for sharing/co-living?"
    )
    
    preferred_tenant_type = models.CharField(
        max_length=50,
        choices=[
            ('FAMILY', 'Family'),
            ('BACHELORS', 'Bachelors'),
            ('COMPANY', 'Company'),
            ('STUDENTS', 'Students'),
            ('ANY', 'Any'),
        ],
        default='ANY',
        null=True,
        blank=True
    )
    
    # --------- Rental Pricing ---------
    rent_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    
    security_deposit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Security deposit amount"
    )
    
    maintenance_charges = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Monthly maintenance charges if any"
    )
    
    is_rent_negotiable = models.BooleanField(
        default=False,
        help_text="Is the rent negotiable?"
    )
    
    # --------- Utilities ---------
    utilities_included = models.BooleanField(
        default=False,
        help_text="Are utilities included in the rent?"
    )
    
    electricity_bill_included = models.BooleanField(default=False)
    water_bill_included = models.BooleanField(default=False)
    internet_included = models.BooleanField(default=False)
    cleaning_included = models.BooleanField(default=False)
    
    # --------- Amenities --------- 
    
    # --------- Rules & Restrictions ---------
    pets_allowed = models.BooleanField(default=False)
    smoking_allowed = models.BooleanField(default=False)
    events_allowed = models.BooleanField(default=False)
    cooking_allowed = models.BooleanField(default=True)
    
    # --------- Common Fields (similar to selling property) ---------
    title = models.CharField(max_length=200,null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    indication = models.ManyToManyField(PropertyIndication, blank=True)

    # Address fields (same as selling property)
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    country = models.ForeignKey("Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="properties")
    state = models.ForeignKey("State", on_delete=models.SET_NULL, null=True, blank=True, related_name="properties")
    district = models.ForeignKey("District", on_delete=models.SET_NULL, null=True, blank=True, related_name="properties")
    taluk = models.ForeignKey("Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="properties")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="properties"
    ) 
    # Referal By 
    approvals = models.CharField(max_length=100, choices=[('APPROVED', 'Approved'), ('NOT_APPROVED', 'Not Approved'), ('DELETED', 'Deleted'), ('VERIFICATION_PENDING', 'Verification Pending')], default='APPROVED', null=True, blank=True)
    status = models.CharField(max_length=15, choices=[('AVAILABLE', 'Available'), ('SOLD', 'Sold'),('DELETED', 'Deleted')], default='AVAILABLE',null=True, blank=True)     
    custom_id = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True) 
    
    remarks = models.TextField(null=True, blank=True)  
      
 
# -------------------- General Property Images --------------------
class RentalPropertyImage(models.Model):
    rental_property = models.ForeignKey(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_general_images"
    )
    image = models.ImageField(upload_to="property/general/") 

# -------------------- Interior Images --------------------
class RentalPropertyInteriorImage(models.Model):
    rental_property = models.ForeignKey(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_interior_images"
    )
    image = models.ImageField(upload_to="property/interior/") 

# -------------------- Exterior Images --------------------
class RentalPropertyExteriorImage(models.Model):
    rental_property = models.ForeignKey(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_exterior_images"
    )
    image = models.ImageField(upload_to="property/exterior/") 

# -------------------- Property Videos --------------------
class RentalPropertyVideo(models.Model):
    rental_property = models.ForeignKey(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_videos_link"
    )
    youtube_video_link = models.URLField() 

# -------------------- Property Location --------------------
class RentalPropertyLocation(models.Model):
    rental_property = models.OneToOneField(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_map_location"
    )
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6) 

# -------------------- Ownership --------------------
class RentalPropertyOwnership(models.Model):
    rental_property = models.OneToOneField(RentalProperty, on_delete=models.CASCADE, related_name="rental_property_ownership")
    owner_full_name = models.CharField(max_length=100, null=True, blank=True)
    owner_phone = models.CharField(max_length=10, null=True, blank=True) 
    owner_email = models.EmailField(max_length=100, null=True, blank=True) 
    owner_place = models.CharField(max_length=100, null=True, blank=True)
    owner_post = models.CharField(max_length=100, null=True, blank=True)
    owner_panchayat_or_municipality_or_corporation = models.CharField(max_length=100, null=True, blank=True)
    owner_taluk = models.CharField(max_length=100, null=True, blank=True)
    owner_district = models.CharField(max_length=100, null=True, blank=True)
    owner_state = models.CharField(max_length=100, null=True, blank=True)
    owner_country = models.CharField(max_length=100, null=True, blank=True) 
    owner_pincode = models.CharField(max_length=100, null=True, blank=True) 
    owner_authorized_delegated_name = models.CharField(max_length=100, null=True, blank=True)
    owner_authorized_delegated_contact_number = models.CharField(max_length=100, null=True, blank=True)

# -------------------- Referral Information --------------------
class RentalPropertyReferral(models.Model):
    rental_property = models.ForeignKey(
        RentalProperty, on_delete=models.CASCADE, related_name="rental_property_referrals"
    )
    referral_person_name = models.CharField(max_length=100, null=True, blank=True)
    referral_person_contact_number = models.CharField(max_length=100, null=True, blank=True)
    referral_by = models.CharField(max_length=100, choices=[('BUILDER', 'Builder'), ('AGENT', 'Agent'), ('OWNER', 'Owner'), ('REFERAL', 'Referal'), ('DEALER', 'Dealer'), ('INFORMER', 'Informer'), ('ADVERTISEMENT', 'Advertisement'), ('OTHER', 'Other')], default='OTHER', null=True, blank=True)
    referral_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="rental_property_referrals")