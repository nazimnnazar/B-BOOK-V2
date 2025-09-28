from django.urls import path 
from administration.property import add_property_view ,manage_property_view
from administration.rental import add_rental_view,rental_management_view
from administration.buyer_enquiry import add_buyer_enquiry_view
from administration.location import location_add_view
from . import dashboard_view 
from administration.staff_control import staff_control_view
 
urlpatterns = [ 
    # Dashboard--------
    path('admin-dashboard/', dashboard_view.admin_dashboard, name='admin_dashboard'),
    
    # =============PROPERTY=============
    # ----Create----
    path('select-property/', add_property_view.select_property, name='select_property'),
    path('residential-and-commercial-Land',add_property_view.create_land,name='create_land'),
    path('residential-building',add_property_view.create_residential_building,name='create_residential_building'),
    path('commercial-building',add_property_view.create_commercial_building,name='create_commercial_building'),
    # ----List----
    path('all-land/', manage_property_view.all_land, name='all_land'),
    path('all-residential-building/', manage_property_view.all_residential_building, name='all_residential_building'),
    path('all-commercial-building/', manage_property_view.all_commercial_building, name='all_commercial_building'),
    # -----View----
    path('land-view/<int:pk>/', manage_property_view.land_view, name='land_view'),
    path('residential-building-view/<int:pk>/', manage_property_view.residential_building_view, name='residential_building_view'),
    path('commercial-building-view/<int:pk>/', manage_property_view.commercial_building_view, name='commercial_building_view'),
    # ----Edit----
    path('land-edit/<int:pk>/', manage_property_view.land_edit, name='land_edit'),
    path('residential-building-edit/<int:pk>/', manage_property_view.residential_building_edit, name='residential_building_edit'),
    path('commercial-building-edit/<int:pk>/', manage_property_view.commercial_building_edit, name='commercial_building_edit'),

    # =============RENTAL=============
    # ----CREATE----
    path('select-rental-property/', add_rental_view.select_rental_property, name='select_rental_property'), 
    path('rental-land/', add_rental_view.create_rental_land, name='create_rental_land'),
    path('rental-residential-building/', add_rental_view.create_rental_residential_building, name='create_rental_residential_building'),
    path('rental-commercial-building/', add_rental_view.create_rental_commercial_building, name='create_rental_commercial_building'),
    # ----LIST----
    path('all-rental-land/', rental_management_view.all_rental_land, name='all_rental_land'),
    path('all-rental-residential-building/', rental_management_view.all_rental_residential_building, name='all_rental_residential_building'),
    path('all-rental-commercial-building/', rental_management_view.all_rental_commercial_building, name='all_rental_commercial_building'),
    # -----View----
    path('rental-land-view/<int:pk>/', rental_management_view.rental_land_view, name='rental_land_view'),
    path('rental-residential-building-view/<int:pk>/', rental_management_view.rental_residential_building_view, name='rental_residential_building_view'),
    path('rental-commercial-building-view/<int:pk>/', rental_management_view.rental_commercial_building_view, name='rental_commercial_building_view'),
    # ----Edit----
    path('rental-land-edit/<int:pk>/', rental_management_view.rental_land_edit, name='rental_land_edit'),
    path('rental-residential-building-edit/<int:pk>/', rental_management_view.rental_residential_building_edit, name='rental_residential_building_edit'),
    path('rental-commercial-building-edit/<int:pk>/', rental_management_view.rental_commercial_building_edit, name='rental_commercial_building_edit'),
 

    # =============STAFF CONTROL=============
    path('staff-control-dashboard/', staff_control_view.staff_control_dash, name='staff_control_dashboard'),
    path('register-staff/', staff_control_view.register_staff, name='register_staff'),
    path('staff-list/', staff_control_view.staff_list, name='staff_list'),
    # =============Enquiry============= 
    path('buyer-enquiry/', add_buyer_enquiry_view.create_buyer_enquiry, name='create_buyer_enquiry'), 
   
    # =============Location=============
    path('location-add/', location_add_view.country_list, name='location_add'),
    path('state-add/', location_add_view.state_list, name='state_add'),
    path('district-add/', location_add_view.district_list, name='district_add'),
    path('taluk-add/', location_add_view.taluk_list, name='taluk_add'),
    path('panchayat-add/', location_add_view.panchayat_list, name='panchayat_add'),
    # edit----
    path('country-edit/<int:pk>/', location_add_view.country_edit, name='country_edit'),
    path('state-edit/<int:pk>/', location_add_view.state_edit, name='state_edit'),
    path('district-edit/<int:pk>/', location_add_view.district_edit, name='district_edit'),
    path('taluk-edit/<int:pk>/', location_add_view.taluk_edit, name='taluk_edit'),
    path('panchayat-edit/<int:pk>/', location_add_view.panchayat_edit, name='panchayat_edit'),
    # delete----
    path('country-delete/<int:pk>/', location_add_view.country_delete, name='country_delete'),
    path('state-delete/<int:pk>/', location_add_view.state_delete, name='state_delete'),
    path('district-delete/<int:pk>/', location_add_view.district_delete, name='district_delete'),
    path('taluk-delete/<int:pk>/', location_add_view.taluk_delete, name='taluk_delete'),
    path('panchayat-delete/<int:pk>/', location_add_view.panchayat_delete, name='panchayat_delete'),
 
]