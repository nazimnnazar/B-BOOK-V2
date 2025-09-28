from django.db import models 
from .property_models.main_models import * 
from .property_models.land_models import *
from .rental_models import *  
from Property.location.location_models import *
from user_auth.models import Administration, StaffCoordinator, PublicUser
from django.contrib.auth.models import User
from decimal import Decimal  
from .property_models.amenities_models import *
import string
import random



def generate_custom_id(model_class, letter_count=2, number_count=6):
    """
    Generate a unique custom ID with letters + numbers.
    Example: AB123456
    """
    letters = string.ascii_uppercase
    numbers = string.digits

    while True:
        prefix = ''.join(random.choices(letters, k=letter_count))
        numeric_part = ''.join(random.choices(numbers, k=number_count))
        custom_id = f"{prefix}{numeric_part}"
        if not model_class.objects.filter(custom_id=custom_id).exists():
            return custom_id
class Property(models.Model):
    # --------- User Relations ---------
    administration = models.ForeignKey(
        Administration,
        on_delete=models.CASCADE,
        related_name="properties",
        null=True, blank=True
    )
    staff_coordinator = models.ForeignKey(
        StaffCoordinator,
        on_delete=models.CASCADE,
        related_name="properties",
        null=True, blank=True
    )
    public_user = models.ForeignKey(
        PublicUser,
        on_delete=models.CASCADE,
        related_name="properties",
        null=True, blank=True
    )
    # ---------Land Details---------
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
    present_utility_of_land = models.CharField(max_length=100, null=True, blank=True)
    # ---------Residential Building Details---------
    residential_building = models.BooleanField(default=False)
    class ResidentialBuildingType(models.TextChoices):
        INDEPENDENT_HOUSE = 'IND', 'Independent House/Villa'
        APARTMENT_FLAT = 'APT', 'Apartment/Flat'
        DUPLEX_TRIPLEX = 'DUP', 'Duplex/Triplex House'
        ROW_HOUSE = 'ROW', 'Row House'
        STUDIO_APARTMENT = 'STU', 'Studio Apartment' 
        OTHER = 'OTH', 'Other'
    residential_building_type = models.CharField(
        max_length=3,
        choices=ResidentialBuildingType.choices,
        blank=True,
        null=True,
    ) 
    # Residential Building Details---- 
    bhk = models.CharField(
        max_length=10,
        choices=[
            ('1 BHK', '1 BHK'),
            ('2 BHK', '2 BHK'),
            ('3 BHK', '3 BHK'),
            ('4 BHK', '4 BHK'),
            ('5 BHK', '5 BHK'),
            ('6 BHK', '6 BHK'),
            ('7+ BHK', '7+ BHK'),
        ],
        verbose_name="BHK Layout",
        null=True,
        blank=True,
    )

    building_square_feet = models.PositiveIntegerField(
        verbose_name="Building Square Feet",
        null=True,
        blank=True,
        help_text="Total area of the building in square feet"
    )
    
    bedrooms = models.PositiveIntegerField(null=True,blank=True)
    bathrooms = models.PositiveIntegerField(null=True,blank=True)
    kitchens = models.PositiveIntegerField(null=True,blank=True)
    dining_hall = models.BooleanField(default=False, null=True,blank=True)
    hall = models.BooleanField(default=False, null=True,blank=True)
    living_rooms = models.PositiveIntegerField(null=True,blank=True)
    balconies = models.PositiveIntegerField(null=True,blank=True)  
    FURNISHING_CHOICES = [
        ('furnished', 'Furnished'),
        ('semi-furnished', 'Semi-Furnished'),
        ('unfurnished', 'Unfurnished'),
    ]
    furnishing = models.CharField(max_length=20, choices=FURNISHING_CHOICES,default='unfurnished', null=True,blank=True) 
    building_age = models.PositiveIntegerField(null=True,blank=True)
    floor_number = models.PositiveIntegerField(null=True,blank=True)
    total_floors = models.PositiveIntegerField(null=True,blank=True) 
    parking_available = models.BooleanField(default=False, null=True,blank=True)
    ROOF_TYPE_CHOICES = [
        ('concrete', 'Concrete Roof'),
        ('steel', 'Steel Roof'),
        ('ceramic', 'Ceramic Roof'),
        ('odu', 'ODU Roof'),
        ('tile', 'Tile Roof'),
        ('asphalt_shingle', 'Asphalt Shingle Roof'),
        ('wood_shingle', 'Wood Shingle / Shake Roof'),
        ('metal', 'Metal Roof'),
        ('green', 'Green Roof'),
        ('slate', 'Slate Roof'),
        ('flat', 'Flat Roof'),
        ('thatched', 'Thatched Roof'),
        ('glass', 'Glass Roof'),
        ('built_up', 'Built-up Roof (BUR)'),
        ('membrane', 'Membrane Roof'),
        ('composite', 'Composite Roof'),
        ('corrugated', 'Corrugated Roof'),
        ('bitumen', 'Bitumen Roof'),
        ('sloped', 'Sloped Roof'),
        ('domed', 'Domed Roof'),
    ]
    roof_type = models.CharField(max_length=20, choices=ROOF_TYPE_CHOICES, null=True,blank=True)  
    # ------Amenities Details----- 
    # fan = models.PositiveIntegerField(null=True,blank=True)
    # ac = models.PositiveIntegerField(null=True,blank=True)
    # fridge = models.PositiveIntegerField(null=True,blank=True)
    # washing_machine = models.PositiveIntegerField(null=True,blank=True) 
    # water_purifier = models.PositiveIntegerField(null=True,blank=True)
    # bed = models.PositiveIntegerField(null=True,blank=True)
    # sofa = models.PositiveIntegerField(null=True,blank=True) 
    # dining_table = models.PositiveIntegerField(null=True,blank=True)
    # cupboard = models.PositiveIntegerField(null=True,blank=True)  
    # tv = models.PositiveIntegerField(null=True,blank=True) 
    # wifi = models.BooleanField(default=False, null=True,blank=True)
    amenities = models.ManyToManyField(Amenity, blank=True, related_name="properties")

    # ---------Commercial Building Details---------
    commercial_building = models.BooleanField(default=False)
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
    )
     
    # Office & Workspaces
    office_rooms = models.PositiveIntegerField(null=True, blank=True) 

    # Hotels/Resorts
    total_rooms = models.PositiveIntegerField(null=True, blank=True) 
    # Retail Spaces
    total_shops = models.PositiveIntegerField(null=True, blank=True) 
    
    # cb(commercial building)
    cb_total_floors = models.PositiveIntegerField(null=True, blank=True)
    cb_floor_number = models.PositiveIntegerField(null=True, blank=True)
    cb_building_age = models.PositiveIntegerField(null=True, blank=True)
    # Facilities & Amenities
    has_parking = models.BooleanField(default=False,  null=True, blank=True)
    elevator_available = models.BooleanField(default=False, null=True, blank=True)
    has_security = models.BooleanField(default=False, null=True, blank=True)
    power_backup = models.BooleanField(default=False, null=True, blank=True)
    fire_safety = models.BooleanField(default=False, null=True, blank=True)
    internet_connectivity = models.BooleanField(default=False, null=True, blank=True) 

     
    # ---Property advertising---
    title = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    indication = models.ManyToManyField(PropertyIndication, blank=True)
    
    # ----Property Price----
    property_price_per_cent = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    property_total_price = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    property_price_negotiable = models.BooleanField(default=False, null=True, blank=True) 
    

    # ----Property Mesherment-----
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

    # ----Address----
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    # Foreign key references
    country = models.ForeignKey("Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="addresses")
    state = models.ForeignKey("State", on_delete=models.SET_NULL, null=True, blank=True, related_name="addresses")
    district = models.ForeignKey("District", on_delete=models.SET_NULL, null=True, blank=True, related_name="addresses")
    taluk = models.ForeignKey("Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="addresses")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="addresses"
    ) 

    # ---------Common Fields--------- 
    hide_property = models.BooleanField(
        default=False,
        verbose_name="Hide from public view",
        help_text="Check this to hide this property from public listings"
    )
    approvals = models.CharField(max_length=100, choices=[('APPROVED', 'Approved'), ('NOT_APPROVED', 'Not Approved'), ('DELETED', 'Deleted'), ('VERIFICATION_PENDING', 'Verification Pending')], default='APPROVED', null=True, blank=True)
    status = models.CharField(max_length=15, choices=[('AVAILABLE', 'Available'), ('SOLD', 'Sold'),('DELETED', 'Deleted')], default='AVAILABLE',null=True, blank=True)   
    custom_id = models.CharField(max_length=10, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 
    
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True) 

    remarks = models.TextField(null=True, blank=True)
    more_info_notes = models.TextField(null=True, blank=True, help_text="Extra details about the property")
    def save(self, *args, **kwargs): 
        if not self.pk and self.public_user:
            self.approvals = "VERIFICATION_PENDING"
 
        if self.property_price_per_cent is not None and self.cent is not None:
            self.property_total_price = (
                (self.property_price_per_cent or Decimal("0.00")) *
                (self.cent or Decimal("0.00"))
            )
        else:
            self.property_total_price = None

        if self.panchayat_or_municipality_or_corporation:
            taluk = self.panchayat_or_municipality_or_corporation.taluk
            district = taluk.district
            state = district.state
            country = state.country 
            self.taluk = taluk
            self.district = district
            self.state = state
            self.country = country
        if not self.custom_id:
            self.custom_id = generate_custom_id(Property, letter_count=2, number_count=6)
        super().save(*args, **kwargs)

# -------------------- General Property Images --------------------
class PropertyImage(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="general_images"
    )
    image = models.ImageField(upload_to="property/general/") 


# -------------------- Interior Images --------------------
class PropertyInteriorImage(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="interior_images"
    )
    image = models.ImageField(upload_to="property/interior/") 


# -------------------- Exterior Images --------------------
class PropertyExteriorImage(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="exterior_images"
    )
    image = models.ImageField(upload_to="property/exterior/") 


# -------------------- Floorplan Images --------------------
class PropertyFloorplan(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="property_floorplans"
    )
    image = models.ImageField(upload_to="property/floorplans/") 


# -------------------- Blueprint Images --------------------
class PropertyBlueprint(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="property_blueprints"
    )
    image = models.ImageField(upload_to="property/blueprints/") 


# -------------------- Property Videos --------------------
class PropertyVideo(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="videos_link"
    )
    youtube_video_link = models.URLField() 

# -------------------- Property Location --------------------
class PropertyLocation(models.Model):
    property = models.OneToOneField(
        Property, on_delete=models.CASCADE, related_name="property_map_location"
    )
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6) 

# -------------------- Nearby Bus Stops --------------------
class PropertyNearbyBusStop(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="nearby_bus_stops"
    )
    name = models.CharField(max_length=100)
    distance_km = models.DecimalField(max_digits=5, decimal_places=2)  


# -------------------- Nearby Towns --------------------
class PropertyNearbyTown(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="nearby_towns"
    )
    name = models.CharField(max_length=100)
    distance_km = models.DecimalField(max_digits=5, decimal_places=2)


# -------------------- Amenities --------------------
class PropertyAmenities(models.Model):
    property = models.OneToOneField(
        Property, on_delete=models.CASCADE, related_name="within_amenities"
    )
    within_2_km_radius = models.ManyToManyField("WithIn2KMRadius", blank=True)
    within_5_km_radius = models.ManyToManyField("WithIn5KMRadius", blank=True)
    within_10_km_radius = models.ManyToManyField("WithIn10KMRadius", blank=True)


# -------------------- Property More Details --------------------
class PropertyMoreDetails(models.Model):
    property = models.OneToOneField(
        Property, on_delete=models.CASCADE, related_name="property_more_details"
    )
    ward_name = models.CharField(max_length=100, null=True, blank=True)
    ward_no = models.CharField(max_length=100, null=True, blank=True)

    town_form = models.CharField(max_length=100, null=True, blank=True)
    town_to = models.CharField(max_length=100, null=True, blank=True)
    town_name = models.CharField(max_length=100, null=True, blank=True)
    town_radius = models.CharField(max_length=100, null=True, blank=True)

    water_source = models.ManyToManyField("WaterSource", blank=True)
    electricity_source = models.ManyToManyField("ElectricitySource", blank=True)

    view_point = models.ManyToManyField("ViewPoint", blank=True)
    view_distance = models.CharField(max_length=100, null=True, blank=True)
    view_radius = models.CharField(max_length=100, null=True, blank=True)

    ready_for_part_sale = models.BooleanField(default=False)
    exchange_cash_part = models.BooleanField(default=False)
    exchange_property_part = models.BooleanField(default=False)

    upcomming_project_name = models.CharField(max_length=100, null=True, blank=True)
    current_sources_of_income = models.CharField(max_length=100, null=True, blank=True)
    types_of_soil = models.ManyToManyField("TypesOfSoil", blank=True)



# -------------------- Ownership --------------------
class Ownership(models.Model):
    property = models.OneToOneField(Property, on_delete=models.CASCADE, related_name="ownership")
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
class PropertyReferral(models.Model):
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name="referrals"
    )
    # Manual Entry (External Person)
    referral_person_name = models.CharField(max_length=100, null=True, blank=True)
    referral_person_contact_number = models.CharField(max_length=100, null=True, blank=True)

    # Referral Type
    REFERRAL_BY_CHOICES = [
        ("BUILDER", "Builder"),
        ("AGENT", "Agent"),
        ("OWNER", "Owner"),
        ("REFERAL", "Referral"),
        ("DEALER", "Dealer"),
        ("INFORMER", "Informer"),
        ("ADVERTISEMENT", "Advertisement"),
        ("OTHER", "Other"),
    ]
    referral_by = models.CharField(max_length=20, choices=REFERRAL_BY_CHOICES, null=True, blank=True)

    # System Referral (Internal User)
    referral_user = models.ForeignKey(
        User, on_delete=models.SET_NULL, related_name="referred_properties", null=True, blank=True
    ) 

    def __str__(self):
        if self.referral_user:
            return f"{self.referral_user.username} → {self.property.title}"
        return f"{self.referral_person_name or 'Unknown'} → {self.property.title}"

