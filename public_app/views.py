from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
import django_filters
from Property.models import Property, State, District, Taluk, PanchayatOrMunicipalityOrCorporation
from Property.rental_models import RentalProperty
from .serializers import (
    PropertySerializer, StateSerializer, DistrictSerializer, TalukSerializer,
    PanchayatSerializer, LandPropertySerializer, ResidentialPropertySerializer,
    CommercialPropertySerializer, StateWithDetailsSerializer, RentalPropertySerializer
)

# Pagination class
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 9
    page_size_query_param = 'page_size'
    max_page_size = 100

# Filter class for properties
class PropertyFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='property_total_price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='property_total_price', lookup_expr='lte')
    place = django_filters.CharFilter(field_name='place', lookup_expr='icontains')
    post = django_filters.CharFilter(field_name='post', lookup_expr='icontains')
    local_body = django_filters.CharFilter(
        field_name='panchayat_or_municipality_or_corporation__name', lookup_expr='icontains'
    )
    taluk = django_filters.CharFilter(field_name='taluk__name', lookup_expr='icontains')
    district = django_filters.CharFilter(field_name='district__name', lookup_expr='icontains')
    state = django_filters.CharFilter(field_name='state__name', lookup_expr='icontains')
    country = django_filters.CharFilter(field_name='country__name', lookup_expr='icontains')
    cent = django_filters.NumberFilter(field_name='cent', lookup_expr='exact')
    acre = django_filters.NumberFilter(field_name='acre', lookup_expr='exact')
    square_feet = django_filters.NumberFilter(field_name='building_square_feet', lookup_expr='exact')
    square_meter = django_filters.NumberFilter(field_name='square_meter', lookup_expr='exact')
    road_width_feet = django_filters.NumberFilter(field_name='road_width_feet', lookup_expr='exact')
    road_width_meter = django_filters.NumberFilter(field_name='road_width_meter', lookup_expr='exact')
    land_category_type = django_filters.ChoiceFilter(field_name='land_category_type', choices=Property.LandCategory.choices)
    residential_building_type = django_filters.ChoiceFilter(field_name='residential_building_type', choices=Property.ResidentialBuildingType.choices)
    commercial_building_type = django_filters.ChoiceFilter(field_name='commercial_building_type', choices=Property.CommercialBuildingType.choices)
    furnishing = django_filters.ChoiceFilter(field_name='furnishing', choices=Property.FURNISHING_CHOICES)
    bhk = django_filters.ChoiceFilter(field_name='bhk', choices=[(choice[0], choice[1]) for choice in Property._meta.get_field('bhk').choices])

    class Meta:
        model = Property
        fields = {
            'property_total_price': ['gte', 'lte'],
            'place': ['icontains'],
            'post': ['icontains'],
            'panchayat_or_municipality_or_corporation__name': ['icontains'],
            'taluk__name': ['icontains'],
            'district__name': ['icontains'],
            'state__name': ['icontains'],
            'country__name': ['icontains'],
            'cent': ['exact'],
            'acre': ['exact'],
            'building_square_feet': ['exact'],
            'square_meter': ['exact'],
            'road_width_feet': ['exact'],
            'road_width_meter': ['exact'],
            'land_category_type': ['exact'],
            'residential_building_type': ['exact'],
            'commercial_building_type': ['exact'],
            'furnishing': ['exact'],
            'bhk': ['exact'],
        }

    def filter_queryset(self, queryset):
        for name, value in self.form.cleaned_data.items():
            if value is None or value == '':
                continue
            queryset = self.filters[name].filter(queryset, value)
        return queryset

# Filter class for rental properties
class RentalPropertyFilter(django_filters.FilterSet):
    min_rent = django_filters.NumberFilter(field_name='rent_amount', lookup_expr='gte')
    max_rent = django_filters.NumberFilter(field_name='rent_amount', lookup_expr='lte')
    place = django_filters.CharFilter(field_name='place', lookup_expr='icontains')
    post = django_filters.CharFilter(field_name='post', lookup_expr='icontains')
    local_body = django_filters.CharFilter(
        field_name='panchayat_or_municipality_or_corporation__name', lookup_expr='icontains'
    )
    taluk = django_filters.CharFilter(field_name='taluk__name', lookup_expr='icontains')
    district = django_filters.CharFilter(field_name='district__name', lookup_expr='icontains')
    state = django_filters.CharFilter(field_name='state__name', lookup_expr='icontains')
    country = django_filters.CharFilter(field_name='country__name', lookup_expr='icontains')
    rental_type = django_filters.ChoiceFilter(field_name='rental_type', choices=RentalProperty.RENTAL_TYPE_CHOICES)
    furnishing = django_filters.ChoiceFilter(field_name='furnishing', choices=RentalProperty.FURNISHING_CHOICES)
    bhk = django_filters.ChoiceFilter(field_name='bhk', choices=[(choice[0], choice[1]) for choice in RentalProperty._meta.get_field('bhk').choices])
    land_category_type = django_filters.ChoiceFilter(field_name='land_category_type', choices=RentalProperty.LandCategory.choices)
    residential_building_type = django_filters.ChoiceFilter(field_name='residential_building_type', choices=RentalProperty.ResidentialBuildingType.choices)
    commercial_building_type = django_filters.ChoiceFilter(field_name='commercial_building_type', choices=RentalProperty.CommercialBuildingType.choices)
    available_from = django_filters.DateFilter(field_name='available_from', lookup_expr='exact')
    preferred_tenant_type = django_filters.ChoiceFilter(
        field_name='preferred_tenant_type',
        choices=[(choice[0], choice[1]) for choice in RentalProperty._meta.get_field('preferred_tenant_type').choices]
    )
    utilities_included = django_filters.BooleanFilter(field_name='utilities_included')
    pets_allowed = django_filters.BooleanFilter(field_name='pets_allowed')

    class Meta:
        model = RentalProperty
        fields = {
            'rent_amount': ['gte', 'lte'],
            'place': ['icontains'],
            'post': ['icontains'],
            'panchayat_or_municipality_or_corporation__name': ['icontains'],
            'taluk__name': ['icontains'],
            'district__name': ['icontains'],
            'state__name': ['icontains'],
            'country__name': ['icontains'],
            'rental_type': ['exact'],
            'furnishing': ['exact'],
            'bhk': ['exact'],
            'land_category_type': ['exact'],
            'residential_building_type': ['exact'],
            'commercial_building_type': ['exact'],
            'available_from': ['exact'],
            'preferred_tenant_type': ['exact'],
            'utilities_included': ['exact'],
            'pets_allowed': ['exact'],
        }

# Property detail view
class PropertyDetailAPIView(generics.RetrieveAPIView):
    serializer_class = PropertySerializer
    lookup_field = 'id'
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING']
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'ownership', 'property_map_location', 'within_amenities', 'property_more_details'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'indication', 'amenities',
            'general_images', 'interior_images', 'exterior_images',
            'property_floorplans', 'property_blueprints', 'videos_link',
            'nearby_bus_stops', 'nearby_towns', 'referrals'
        )

# General property list view
class PropertyListAPIView(generics.ListAPIView):
    serializer_class = PropertySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING']
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'ownership', 'property_map_location', 'within_amenities', 'property_more_details'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'indication', 'amenities',
            'general_images', 'interior_images', 'exterior_images',
            'property_floorplans', 'property_blueprints', 'videos_link',
            'nearby_bus_stops', 'nearby_towns', 'referrals'
        ).order_by('-created_at')
        property_type = self.request.query_params.get('property_type')
        if property_type:
            if property_type == 'land':
                queryset = queryset.filter(land_category=True)
            elif property_type == 'residential':
                queryset = queryset.filter(residential_building=True)
            elif property_type == 'commercial':
                queryset = queryset.filter(commercial_building=True)
        return queryset

# Land property list view
class LandPropertyListAPIView(generics.ListAPIView):
    serializer_class = LandPropertySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING'],
            land_category=True
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'general_images'
        ).order_by('-created_at')
# Add this to public_app/views.py
class LandPropertyDetailAPIView(generics.RetrieveAPIView):
    serializer_class = LandPropertySerializer
    lookup_field = 'id'
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING'],
            land_category=True
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'general_images'
        )

# Residential property list view
class ResidentialPropertyListAPIView(generics.ListAPIView):
    serializer_class = ResidentialPropertySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING'],
            residential_building=True
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation'
        ).prefetch_related(
            'general_images', 'interior_images', 'exterior_images', 'property_floorplans'
        ).order_by('-created_at')

# Commercial property list view
class CommercialPropertyListAPIView(generics.ListAPIView):
    serializer_class = CommercialPropertySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Property.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING'],
            commercial_building=True
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation'
        ).prefetch_related(
            'general_images', 'interior_images', 'exterior_images', 'property_floorplans'
        ).order_by('-created_at')

# Rental property detail view
class RentalPropertyDetailAPIView(generics.RetrieveAPIView):
    serializer_class = RentalPropertySerializer
    lookup_field = 'id'
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return RentalProperty.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING']
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'administration', 'staff_coordinator', 'public_user'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'indication', 'referral_user'
        )

# Rental property list view
class RentalPropertyListAPIView(generics.ListAPIView):
    serializer_class = RentalPropertySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = RentalPropertyFilter
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = RentalProperty.objects.filter(
            is_deleted=False,
            hide_property=False,
            approvals__in=['APPROVED', 'VERIFICATION_PENDING']
        ).select_related(
            'country', 'state', 'district', 'taluk', 'panchayat_or_municipality_or_corporation',
            'administration', 'staff_coordinator', 'public_user'
        ).prefetch_related(
            'types_of_land', 'scope_of_land', 'indication', 'referral_user'
        ).order_by('-created_at')
        return queryset

# State list view
class StateListAPIView(generics.ListAPIView):
    serializer_class = StateSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = State.objects.select_related('country').all()
        country = self.request.query_params.get('country')
        state_name = self.request.query_params.get('name')
        if country:
            queryset = queryset.filter(country__name__icontains=country)
        if state_name:
            queryset = queryset.filter(name__icontains=state_name)
        return queryset.order_by('name')

# District list view
class DistrictListAPIView(generics.ListAPIView):
    serializer_class = DistrictSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = District.objects.select_related('state__country').all()
        state_id = self.request.query_params.get('state')
        if state_id:
            try:
                queryset = queryset.filter(state_id=state_id)
            except ValueError:
                pass
        return queryset.order_by('name')

# Taluk list view
class TalukListAPIView(generics.ListAPIView):
    serializer_class = TalukSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Taluk.objects.select_related('district__state__country').all()
        district_id = self.request.query_params.get('district')
        if district_id:
            try:
                queryset = queryset.filter(district_id=district_id)
            except ValueError:
                pass
        return queryset.order_by('name')

# Panchayat list view
class PanchayatListAPIView(generics.ListAPIView):
    serializer_class = PanchayatSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = PanchayatOrMunicipalityOrCorporation.objects.select_related(
            'taluk__district__state__country'
        ).all()
        taluk_id = self.request.query_params.get('taluk')
        if taluk_id:
            try:
                queryset = queryset.filter(taluk_id=taluk_id)
            except ValueError:
                pass
        return queryset.order_by('name')

# State with details view
class StateDetailsAPIView(generics.ListAPIView):
    serializer_class = StateWithDetailsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = State.objects.select_related('country').prefetch_related(
            'districts__taluks__panchayats'
        )
        state_name = self.request.query_params.get('name')
        if state_name:
            queryset = queryset.filter(name__icontains=state_name)
        return queryset.order_by('name')