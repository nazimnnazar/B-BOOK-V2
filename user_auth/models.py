from django.db import models
from django.contrib.auth.models import User
from Property.location.location_models import *
from user_auth.activitylog_models import ActivityLog

# ========================
# Common Choices
# ========================
GENDER_CHOICES = [
    ("male", "Male"),
    ("female", "Female"),
    ("other", "Other"),
]

ACTIVITY_STATUS = [
    ("active", "Active"),
    ("inactive", "Inactive"),
    ("suspended", "Suspended"),
]
 
# ========================
# Administration User
# ========================
class Administration(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="administration_profile")

    # Personal Details
    full_name = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_photo = models.ImageField(upload_to="profiles/admin/", blank=True, null=True)

    # Contact Details
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    secondary_phone = models.CharField(max_length=20, blank=True, null=True)

    # Address Details
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    # Foreign key references
    country = models.ForeignKey("Property.Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="admin_addresses")
    state = models.ForeignKey("Property.State", on_delete=models.SET_NULL, null=True, blank=True, related_name="admin_addresses")
    district = models.ForeignKey("Property.District", on_delete=models.SET_NULL, null=True, blank=True, related_name="admin_addresses")
    taluk = models.ForeignKey("Property.Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="admin_addresses")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "Property.PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="admin_addresses"
    )



    # Professional Details
    designation = models.CharField(max_length=100, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)

    # Activity
    join_date = models.DateField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=ACTIVITY_STATUS, default="active")

    def __str__(self):
        return f"Administration - {self.full_name or self.user.username}"


# ========================
# Staff User
# ========================
class StaffCoordinator(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="staffcoordinator_profile")

    # Personal Details
    full_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_photo = models.ImageField(upload_to="profiles/staff/", blank=True, null=True)

    # Contact Details
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    emergency_contact = models.CharField(max_length=20, blank=True, null=True)

    # Address Details 
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True) 
    # Foreign key references
    country = models.ForeignKey("Property.Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="staff_addresses")
    state = models.ForeignKey("Property.State", on_delete=models.SET_NULL, null=True, blank=True, related_name="staff_addresses")
    district = models.ForeignKey("Property.District", on_delete=models.SET_NULL, null=True, blank=True, related_name="staff_addresses")
    taluk = models.ForeignKey("Property.Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="staff_addresses")
    # +
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "Property.PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_addresses"
    )
    # Permission Area (NEW)
    permitted_panchayats = models.ManyToManyField(
        "Property.PanchayatOrMunicipalityOrCorporation",
        blank=True,
        related_name="permitted_staff"
    )

    # Professional Details
    job_title = models.CharField(max_length=100, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)

    # Activity
    join_date = models.DateField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=ACTIVITY_STATUS, default="active")

    def __str__(self):
        return f"Staff - {self.full_name or self.user.username}"


# ========================
# Public User
# ========================
class UserRole(models.TextChoices):
    AGENT = "agent", "Agent"
    SELLER = "seller", "Seller" 
    REAL_ESTATE_BROKER = "real_estate_broker", "Real Estate Broker"
    REFERRAL = "referral", "Referral"   
    INFORMER = "informer", "Informer"


class PublicUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="public_profile")

    # Role (single-role version)
    user_role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        blank=True,
        null=True
    )

    # Personal Details
    full_name = models.CharField(max_length=150)
    gender = models.CharField(
        max_length=10,
        choices=[("male", "Male"), ("female", "Female"), ("other", "Other")],
        blank=True,
        null=True
    )
    date_of_birth = models.DateField(blank=True, null=True)
    profile_photo = models.ImageField(upload_to="profiles/public/", blank=True, null=True)
    # Contact Details
    phone = models.CharField(max_length=10, unique=True) 
    whatsapp_contact = models.CharField(max_length=20, blank=True, null=True)

    # Address Details
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    # Foreign key references
    country = models.ForeignKey("Property.Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="public_addresses")
    state = models.ForeignKey("Property.State", on_delete=models.SET_NULL, null=True, blank=True, related_name="public_addresses")
    district = models.ForeignKey("Property.District", on_delete=models.SET_NULL, null=True, blank=True, related_name="public_addresses")
    taluk = models.ForeignKey("Property.Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="public_addresses")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "Property.PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="public_addresses"
    )

    terms_and_conditions = models.BooleanField(default=False)
    # Activity
    join_date = models.DateField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=20,
        choices=[("active", "Active"), ("inactive", "Inactive"), ("suspended", "Suspended")],
        default="active"
    )

    last_seen = models.DateTimeField(null=True, blank=True)
    is_online = models.BooleanField(default=False)

    def update_activity(self):
        """Update last_seen and online status"""
        self.last_seen = timezone.now()
        self.is_online = True
        self.save(update_fields=["last_seen", "is_online"])

    def mark_offline(self):
        """Manually mark as offline (e.g., on logout)"""
        self.is_online = False
        self.save(update_fields=["is_online"])

    def online_status(self):
        """Return True if user is online (within last 5 min)"""
        if self.last_seen:
            return (timezone.now() - self.last_seen).seconds < 300  # 5 min
        return False

    def save(self, *args, **kwargs):
        """Ensure that User.username = phone number (only if not set already)"""
        if self.phone and not self.user.username:
            self.user.username = self.phone
            self.user.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"PublicUser - {self.full_name or self.phone}"

    def profile_completion(self):
        """Return profile completion percentage"""
        fields_to_check = [
            self.full_name,
            self.gender,
            self.date_of_birth,
            self.profile_photo,
            self.whatsapp_contact,
            self.place,
            self.post,
            self.pincode,
            self.address,
            self.landmark,
            self.land_name,
            self.country,
            self.state,
            self.district,
            self.taluk,
            self.panchayat_or_municipality_or_corporation,
        ]

        filled_fields = sum(1 for field in fields_to_check if field not in [None, "", False])
        total_fields = len(fields_to_check)

        return int((filled_fields / total_fields) * 100) if total_fields > 0 else 0

# ========================
# Buyer User
# ========================
class Buyer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="buyer_profile", null=True, blank=True)
    phone = models.CharField(max_length=12, unique=True)   # main identifier for OTP login
    full_name = models.CharField(max_length=150, blank=True, null=True)

 

    # Address Details
    place = models.CharField(max_length=100, null=True, blank=True)
    post = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    landmark = models.CharField(max_length=200, null=True, blank=True)
    land_name = models.CharField(max_length=100, null=True, blank=True)

    # Foreign key references (locations)
    country = models.ForeignKey("Property.Country", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_addresses")
    state = models.ForeignKey("Property.State", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_addresses")
    district = models.ForeignKey("Property.District", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_addresses")
    taluk = models.ForeignKey("Property.Taluk", on_delete=models.SET_NULL, null=True, blank=True, related_name="buyer_addresses")
    panchayat_or_municipality_or_corporation = models.ForeignKey(
        "Property.PanchayatOrMunicipalityOrCorporation",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="buyer_addresses"
    )
    
    # Activity
    join_date = models.DateField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)
    is_online = models.BooleanField(default=False)

    def __str__(self):
        return f"Buyer - {self.full_name or self.phone}"

    def update_activity(self):
        """Update last_active and online status"""
        self.last_active = timezone.now()
        self.is_online = True
        self.save(update_fields=["last_active", "is_online"])

    def mark_offline(self):
        """Mark buyer as offline"""
        self.is_online = False
        self.save(update_fields=["is_online"])

    def online_status(self):
        """Check if buyer is online (last 5 min)"""
        return (timezone.now() - self.last_active).seconds < 300 if self.last_active else False


