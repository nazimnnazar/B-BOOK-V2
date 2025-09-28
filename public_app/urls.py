from django.urls import path
from .views import (
    PropertyListAPIView, PropertyDetailAPIView, RentalPropertyListAPIView,
    RentalPropertyDetailAPIView, StateListAPIView, DistrictListAPIView,
    TalukListAPIView, PanchayatListAPIView, LandPropertyListAPIView,
    ResidentialPropertyListAPIView, CommercialPropertyListAPIView,
    StateDetailsAPIView, LandPropertyDetailAPIView
)

urlpatterns = [
    path('api/properties/', PropertyListAPIView.as_view(), name='property-list'),
    path('api/properties/<int:id>/', PropertyDetailAPIView.as_view(), name='property-detail'),
    path('api/rental-properties/', RentalPropertyListAPIView.as_view(), name='rental-property-list'),
    path('api/rental-properties/<int:id>/', RentalPropertyDetailAPIView.as_view(), name='rental-property-detail'),
    path('api/land-properties/', LandPropertyListAPIView.as_view(), name='land-property-list'),
    path('api/land-properties/<int:id>/', LandPropertyDetailAPIView.as_view(), name='land-property-detail'),
    path('api/residential-properties/', ResidentialPropertyListAPIView.as_view(), name='residential-property-list'),
    path('api/commercial-properties/', CommercialPropertyListAPIView.as_view(), name='commercial-property-list'),
    path('api/locations/states/', StateListAPIView.as_view(), name='state-list'),
    path('api/locations/districts/', DistrictListAPIView.as_view(), name='district-list'),
    path('api/locations/taluks/', TalukListAPIView.as_view(), name='taluk-list'),
    path('api/locations/panchayats/', PanchayatListAPIView.as_view(), name='panchayat-list'),
    path('api/locations/state-details/', StateDetailsAPIView.as_view(), name='state-details'),
]