from rest_framework import serializers
from Property.models import Property, State, District, Taluk, PanchayatOrMunicipalityOrCorporation
from Property.rental_models import RentalProperty
from Property.property_models.main_models import (
    WithIn2KMRadius, WithIn5KMRadius, WithIn10KMRadius,
    WaterSource, ElectricitySource, ViewPoint, TypesOfSoil, PropertyIndication
)
from Property.property_models.land_models import TypesOfLand, ScopeOfLand
from Property.models import (
    PropertyImage, PropertyInteriorImage, PropertyExteriorImage,
    PropertyFloorplan, PropertyBlueprint, PropertyVideo,
    PropertyLocation, PropertyNearbyBusStop, PropertyNearbyTown,
    PropertyAmenities, PropertyMoreDetails, Ownership, PropertyReferral
)

# Nested serializers for location details
class PanchayatSerializer(serializers.ModelSerializer):
    class Meta:
        model = PanchayatOrMunicipalityOrCorporation
        fields = ['id', 'name']

class TalukSerializer(serializers.ModelSerializer):
    panchayats = PanchayatSerializer(many=True, read_only=True)
    class Meta:
        model = Taluk
        fields = ['id', 'name', 'panchayats']

class DistrictSerializer(serializers.ModelSerializer):
    taluks = TalukSerializer(many=True, read_only=True)
    class Meta:
        model = District
        fields = ['id', 'name', 'taluks']

class StateWithDetailsSerializer(serializers.ModelSerializer):
    districts = DistrictSerializer(many=True, read_only=True)
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    class Meta:
        model = State
        fields = ['id', 'name', 'country', 'districts']

# Basic serializers for location filtering
class StateSerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    class Meta:
        model = State
        fields = ['id', 'name', 'country']

class DistrictSerializer(serializers.ModelSerializer):
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    country = serializers.CharField(source='state.country.name', read_only=True, allow_null=True)
    class Meta:
        model = District
        fields = ['id', 'name', 'state', 'country']

class TalukSerializer(serializers.ModelSerializer):
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='district.state.name', read_only=True, allow_null=True)
    country = serializers.CharField(source='district.state.country.name', read_only=True, allow_null=True)
    class Meta:
        model = Taluk
        fields = ['id', 'name', 'district', 'state', 'country']

class PanchayatSerializer(serializers.ModelSerializer):
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='taluk.district.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='taluk.district.state.name', read_only=True, allow_null=True)
    country = serializers.CharField(source='taluk.district.state.country.name', read_only=True, allow_null=True)
    class Meta:
        model = PanchayatOrMunicipalityOrCorporation
        fields = ['id', 'name', 'taluk', 'district', 'state', 'country']

# Serializers for related models
class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['id', 'image']

class PropertyInteriorImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyInteriorImage
        fields = ['id', 'image']

class PropertyExteriorImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyExteriorImage
        fields = ['id', 'image']

class PropertyFloorplanSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyFloorplan
        fields = ['id', 'image']

class PropertyBlueprintSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyBlueprint
        fields = ['id', 'image']

class PropertyVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyVideo
        fields = ['id', 'youtube_video_link']

class PropertyLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyLocation
        fields = ['id', 'latitude', 'longitude']

class PropertyNearbyBusStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyNearbyBusStop
        fields = ['id', 'name', 'distance_km']

class PropertyNearbyTownSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyNearbyTown
        fields = ['id', 'name', 'distance_km']

class PropertyAmenitiesSerializer(serializers.ModelSerializer):
    within_2_km_radius = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    within_5_km_radius = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    within_10_km_radius = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    class Meta:
        model = PropertyAmenities
        fields = ['id', 'within_2_km_radius', 'within_5_km_radius', 'within_10_km_radius']

class PropertyMoreDetailsSerializer(serializers.ModelSerializer):
    water_source = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    electricity_source = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    view_point = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    types_of_soil = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    class Meta:
        model = PropertyMoreDetails
        fields = [
            'id', 'ward_name', 'ward_no', 'town_form', 'town_to', 'town_name',
            'town_radius', 'water_source', 'electricity_source', 'view_point',
            'view_distance', 'view_radius', 'ready_for_part_sale',
            'exchange_cash_part', 'exchange_property_part',
            'upcomming_project_name', 'current_sources_of_income', 'types_of_soil'
        ]

class OwnershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ownership
        fields = [
            'id', 'owner_full_name', 'owner_phone', 'owner_email',
            'owner_place', 'owner_post', 'owner_panchayat_or_municipality_or_corporation',
            'owner_taluk', 'owner_district', 'owner_state', 'owner_country',
            'owner_pincode', 'owner_authorized_delegated_name',
            'owner_authorized_delegated_contact_number'
        ]

class PropertyReferralSerializer(serializers.ModelSerializer):
    referral_user = serializers.CharField(source='referral_user.username', read_only=True, allow_null=True)
    class Meta:
        model = PropertyReferral
        fields = ['id', 'referral_person_name', 'referral_person_contact_number', 'referral_by', 'referral_user']

# Property serializers
class PropertySerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    panchayat_or_municipality_or_corporation = serializers.CharField(
        source='panchayat_or_municipality_or_corporation.name', read_only=True, allow_null=True
    )
    types_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    scope_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    indication = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    amenities = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    general_images = PropertyImageSerializer(many=True, read_only=True)
    interior_images = PropertyInteriorImageSerializer(many=True, read_only=True)
    exterior_images = PropertyExteriorImageSerializer(many=True, read_only=True)
    property_floorplans = PropertyFloorplanSerializer(many=True, read_only=True)
    property_blueprints = PropertyBlueprintSerializer(many=True, read_only=True)
    videos_link = PropertyVideoSerializer(many=True, read_only=True)
    property_map_location = PropertyLocationSerializer(read_only=True)
    nearby_bus_stops = PropertyNearbyBusStopSerializer(many=True, read_only=True)
    nearby_towns = PropertyNearbyTownSerializer(many=True, read_only=True)
    within_amenities = PropertyAmenitiesSerializer(read_only=True)
    property_more_details = PropertyMoreDetailsSerializer(read_only=True)
    ownership = OwnershipSerializer(read_only=True)
    referrals = PropertyReferralSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = '__all__'

class LandPropertySerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    local_body = serializers.CharField(source='panchayat_or_municipality_or_corporation.name', read_only=True, allow_null=True)
    types_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    scope_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    general_images = PropertyImageSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'property_total_price', 'cent', 'acre',
            'square_feet', 'square_meter', 'address', 'place', 'post', 'pincode',
            'landmark', 'country', 'state', 'district', 'taluk', 'local_body',
            'land_category_type', 'types_of_land', 'scope_of_land', 'general_images'
        ]

class ResidentialPropertySerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    local_body = serializers.CharField(source='panchayat_or_municipality_or_corporation.name', read_only=True, allow_null=True)
    general_images = PropertyImageSerializer(many=True, read_only=True)
    interior_images = PropertyInteriorImageSerializer(many=True, read_only=True)
    exterior_images = PropertyExteriorImageSerializer(many=True, read_only=True)
    property_floorplans = PropertyFloorplanSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'property_total_price', 'bhk', 'bedrooms',
            'bathrooms', 'kitchens', 'furnishing', 'building_square_feet', 'address',
            'place', 'post', 'pincode', 'landmark', 'country', 'state', 'district',
            'taluk', 'local_body', 'residential_building_type', 'general_images',
            'interior_images', 'exterior_images', 'property_floorplans'
        ]

class CommercialPropertySerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    local_body = serializers.CharField(source='panchayat_or_municipality_or_corporation.name', read_only=True, allow_null=True)
    general_images = PropertyImageSerializer(many=True, read_only=True)
    interior_images = PropertyInteriorImageSerializer(many=True, read_only=True)
    exterior_images = PropertyExteriorImageSerializer(many=True, read_only=True)
    property_floorplans = PropertyFloorplanSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'property_total_price', 'commercial_building_type',
            'office_rooms', 'total_shops', 'total_rooms', 'cb_total_floors', 'cb_floor_number',
            'address', 'place', 'post', 'pincode', 'landmark', 'country', 'state', 'district',
            'taluk', 'local_body', 'general_images', 'interior_images', 'exterior_images',
            'property_floorplans'
        ]

class RentalPropertySerializer(serializers.ModelSerializer):
    country = serializers.CharField(source='country.name', read_only=True, allow_null=True)
    state = serializers.CharField(source='state.name', read_only=True, allow_null=True)
    district = serializers.CharField(source='district.name', read_only=True, allow_null=True)
    taluk = serializers.CharField(source='taluk.name', read_only=True, allow_null=True)
    panchayat_or_municipality_or_corporation = serializers.CharField(
        source='panchayat_or_municipality_or_corporation.name', read_only=True, allow_null=True
    )
    types_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    scope_of_land = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')
    indication = serializers.SlugRelatedField(many=True, read_only=True, slug_field='name')

    # Explicitly handle image fields from RentalProperty model
    property_image = serializers.ImageField(read_only=True)
    property_image_1 = serializers.ImageField(read_only=True)
    property_image_2 = serializers.ImageField(read_only=True)
    property_image_3 = serializers.ImageField(read_only=True)
    property_image_4 = serializers.ImageField(read_only=True)
    property_image_5 = serializers.ImageField(read_only=True)
    interior_image = serializers.ImageField(read_only=True)
    interior_image_1 = serializers.ImageField(read_only=True)
    interior_image_2 = serializers.ImageField(read_only=True)
    exterior_image = serializers.ImageField(read_only=True)
    exterior_image_1 = serializers.ImageField(read_only=True)
    exterior_image_2 = serializers.ImageField(read_only=True)

    class Meta:
        model = RentalProperty
        fields = [
            'id', 'title', 'description', 'rent_amount', 'security_deposit', 'rental_type',
            'lease_duration_months', 'available_from', 'is_available_for_sharing',
            'preferred_tenant_type', 'address', 'place', 'post', 'pincode', 'landmark',
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'land_category', 'land_category_type', 'types_of_land', 'scope_of_land',
            'residential_building', 'residential_building_type', 'commercial_building',
            'commercial_building_type', 'bhk', 'bedrooms', 'bathrooms', 'kitchens',
            'dining_hall', 'hall', 'living_rooms', 'balconies', 'building_age',
            'floor_number', 'total_floors', 'parking_available', 'furnished_details_available',
            'furnishing', 'fan', 'ac', 'fridge', 'washing_machine', 'microwave',
            'water_purifier', 'bed', 'sofa', 'table', 'chair', 'dining_table',
            'cupboard', 'light', 'chimney', 'tv', 'wifi', 'office_rooms',
            'conference_rooms', 'meeting_rooms', 'reception_area', 'pantry', 'cabins',
            'workstations', 'server_room', 'cafeteria', 'carpet_area', 'display_windows',
            'storage_area', 'washrooms', 'road_facing', 'corner_property', 'loading_docks',
            'ceiling_height', 'fire_safety', 'goods_lift', 'power_backup', 'number_of_rooms',
            'banquet_hall', 'swimming_pool', 'restaurant_in_hotel', 'parking_capacity',
            'utilities_included', 'electricity_bill_included', 'water_bill_included',
            'internet_included', 'cleaning_included', 'pets_allowed', 'smoking_allowed',
            'events_allowed', 'cooking_allowed', 'status', 'created_at', 'updated_at',
            'property_image', 'property_image_1', 'property_image_2', 'property_image_3',
            'property_image_4', 'property_image_5', 'interior_image', 'interior_image_1',
            'interior_image_2', 'exterior_image', 'exterior_image_1', 'exterior_image_2',
            'youtube_video_link', 'latitude', 'longitude', 'owner_full_name', 'owner_phone',
            'owner_whatsapp_number', 'owner_email', 'owner_address', 'owner_home_name',
            'owner_place', 'owner_post', 'owner_panchayat_or_municipality_or_corporation',
            'owner_taluk', 'owner_district', 'owner_state', 'owner_country', 'owner_pincode',
            'owner_authorized_delegated_name', 'owner_authorized_delegated_contact_number',
            'referral_person_name', 'referral_person_contact_number', 'referral_by',
            'indication'
        ]

    def validate(self, data):
        # Ensure rent_amount is provided for certain rental types
        rental_type = data.get('rental_type')
        rent_amount = data.get('rent_amount')
        if rental_type in ['MONTHLY', 'YEARLY', 'LONG_TERM'] and not rent_amount:
            raise serializers.ValidationError({"rent_amount": "Rent amount is required for monthly, yearly, or long-term rentals."})

        # Ensure residential_building_type is provided if residential_building is True
        if data.get('residential_building') and not data.get('residential_building_type'):
            raise serializers.ValidationError({"residential_building_type": "Residential building type is required if residential_building is True."})

        # Ensure commercial_building_type is provided if commercial_building is True
        if data.get('commercial_building') and not data.get('commercial_building_type'):
            raise serializers.ValidationError({"commercial_building_type": "Commercial building type is required if commercial_building is True."})

        return data