from django.urls import path
from staff_app.dash.main_dash import staff_dashboard
from staff_app.property.add_sell_property import *
from staff_app.property.allocated_manage_property import *
from staff_app.rental.add_rental_property import *
from staff_app.rental.allocated_staff_rental_list import *
from staff_app.buyer.add_buyer_enquiry import *
from staff_app.location.location_add import *
from staff_app.staff_entry_list.entry_management import *
from staff_app.profile.staff_profile import *
 
urlpatterns = [
    path('staff-dashboard/', staff_dashboard, name='staff_dashboard'),
    # PROPERTY==========
    # ----CREATE----
    path('property/selection/', select_property, name='staff_property_selection'), 
    path('property/land/create/', add_land_property, name='staff_create_land_property'), 
    path('property/residential/create/', add_residential_building, name='staff_create_residential_building'),
    path('property/commercial/create/', add_commercial_building, name='staff_create_commercial_building'),
    # -----Allocated List-----
    path('property/land/list/', allocated_all_land, name='staff_land_property_list'),
    path('property/residential/list/', all_residential_building, name='staff_residential_building_list'),
    path('property/commercial/list/', all_commercial_building, name='staff_commercial_building_list'),
    # -----View-----
    path('property/property/<int:pk>/detail/', staff_allocated_property_details, name='staff_allocated_property_details'),
    # ------------NEW-EDIT-------------
    path(
        'staff/property/land/<int:pk>/edit/',
        sell_edit_property,
        name='staff_edit_land_property'
    ),
    path('property/land/<int:pk>/edit/', edit_land_property, name='edit_land_property'),
    path('property/residential/<int:pk>/edit/', edit_residential_building, name='edit_residential_building'),
    path('property/commercial/<int:pk>/edit/', edit_commercial_building, name='edit_commercial_building'),

    # -----Approval-----
    path('property/land/update-approval/', update_property_approval, name='update_property_approval'),


    # -----Entry List--------
    path('property/staff/entry/list/land/', staff_entry_list_land, name='staff_entry_list_land'), 
    path('property/staff/entry/list/residential/', staff_entry_list_residential, name='staff_entry_list_residential'),
    path('property/staff/entry/list/commercial/', staff_entry_list_commercial, name='staff_entry_list_commercial'),



    # Rental-Property=====
    # -----Create----- 
    path('rental/land/create/', add_staff_rental_land_property, name='staff_create_rental_land_property'),
    path('rental/residential/create/', add_staff_rental_residential_building, name='staff_create_rental_residential_building'),
    path('rental/commercial/create/', add_staff_rental_commercial_building, name='staff_create_rental_commercial_building'),
    # Allocated Rental Property List-----
    path('rental/land/list/', staff_allocated_all_rental_land, name='staff_allo_rental_land_property_list'),
    path('rental/residential/list/', staff_allocated_all_rental_residential_building, name='staff_allo_rental_residential_building_list'),
    path('rental/commercial/list/', staff_allocated_all_rental_commercial_building, name='staff_allo_rental_commercial_building_list'),
    # -----View-----
    path('rental/property/details/<int:pk>/', staff_rental_property_details, name='staff_rental_property_details'), 
    # -----Edit-----
    path('rental/land/<int:pk>/edit/', staff_rental_land_edit, name='staff_rental_land_edit'),
    path('rental/residential/<int:pk>/edit/', staff_rental_residential_building_edit, name='staff_rental_residential_building_edit'),
    path('rental/commercial/<int:pk>/edit/', staff_rental_commercial_building_edit, name='staff_rental_commercial_building_edit'),
    # Entry Rental List--------
    path('rental/property/staff/entry/list/land/', staff_entry_list_rental_land, name='staff_entry_list_rental_land'),
    path('rental/property/staff/entry/list/residential/', staff_entry_list_rental_residential, name='staff_entry_list_rental_residential'),
    path('rental/property/staff/entry/list/commercial/', staff_entry_list_rental_commercial, name='staff_entry_list_rental_commercial'),

    # Buyer-Enquiry=====
    path('buyer/management/entry/list/coordinator/', staff_buyer_management_entry_list_coordinator, name='staff_buyer_management_entry_list_coordinator'),
    # Create----
    path('buyer/enquiry/create/', add_buyer_enquiry, name='staff_create_buyer_enquiry'),
    # Allocated Buyer Enquiry List-----
    path('buyer/enquiry/allocated/list/', allocated_all_buyer_enquiry, name='staff_allocated_buyer_enquiry_list'),
    # My Entriess ----
    path('buyer/enquiry/my-entriess/list/', my_entriess, name='staff_my_entriess'),
    # -----View-----
    path('buyer/enquiry/<int:pk>/detail/', buyer_enquiry_view, name='staff_buyer_enquiry_detail'), 
    # -----Edit-----
    path('buyer/enquiry/<int:pk>/edit/', buyer_enquiry_edit, name='staff_buyer_enquiry_edit'),


    # Location==========
    # Country----
    path('location/country/list/add/', staff_country_list, name='staff_country_list_add'),
    path('location/country/edit/<int:pk>/', staff_country_edit, name='staff_country_edit'),
    path('location/country/delete/<int:pk>/', staff_country_delete, name='staff_country_delete'),
    # State----
    path('location/country/state/list/add/', staff_state_list, name='staff_state_list_add'),
    path('location/country/state/edit/<int:pk>/', staff_state_edit, name='staff_state_edit'),
    path('location/country/state/delete/<int:pk>/', staff_state_delete, name='staff_state_delete'),
    # District----
    path('location/country/state/district/list/add/', staff_district_list, name='staff_district_list_add'),
    path('location/country/state/district/edit/<int:pk>/', staff_district_edit, name='staff_district_edit'),
    path('location/country/state/district/delete/<int:pk>/', staff_district_delete, name='staff_district_delete'),
    # Taluk----
    path('location/country/state/district/taluk/list/add/', staff_taluk_list, name='staff_taluk_list_add'),
    path('location/country/state/district/taluk/edit/<int:pk>/', staff_taluk_edit, name='staff_taluk_edit'),
    path('location/country/state/district/taluk/delete/<int:pk>/', staff_taluk_delete, name='staff_taluk_delete'),
    # Panchayat----
    path('location/country/state/district/taluk/panchayat/list/add/', staff_panchayat_list, name='staff_panchayat_list_add'),
    path('location/country/state/district/taluk/panchayat/edit/<int:pk>/', staff_panchayat_edit, name='staff_panchayat_edit'),
    path('location/country/state/district/taluk/panchayat/delete/<int:pk>/', staff_panchayat_delete, name='staff_panchayat_delete'),


    # STAFF PROFILE===============
    # PROFILE===============
    path('staff/profile/', staff_profile, name='staff_profile'),
]