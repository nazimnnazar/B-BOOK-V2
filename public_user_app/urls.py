from django.urls import path 
from public_user_app.dashboard.main_dash import *
from public_user_app.profile.profile_views import * 
from public_user_app.entries_list.sell_propperty_view import *
from public_user_app.premium_membership.premium_membership_view import *
from public_user_app.property.sell_property_create import *
from public_user_app.rentals.rental_property_create import *
from public_user_app.entries_list.rental_property_view import *


urlpatterns = [
    path('public/user/dashboard',pb_user_dashboard, name='pb_user_dashboard'), 
    # Profie=======
    path('user/profile',pb_user_profile, name='pb_user_profile'),
    path('user/profile/settings/<int:id>/', pb_user_profile_settings, name='pb_user_profile_settings'),
    path('user/account/permission/delete',pb_user_account_delete, name='pb_user_account_delete'),
    path('user/account/tems-and-conditions',pb_user_account_tems_and_conditions, name='pb_user_account_tems_and_conditions'),
    path('user/profile/activities',pb_user_profile_activities, name='pb_user_profile_activities'),

    # =========Entries-SELll-Property=========
    # List--
    path('entries/sell/property/land/',sell_propperty_land_view, name='sell_propperty_land_view'),
    path('entries/sell/property/residential-building/',sell_propperty_residential_building_view, name='sell_propperty_residential_building_view'),
    path('entries/sell/property/commercial-building/',sell_propperty_commercial_building_view, name='sell_propperty_commercial_building_view'),
    # View--
    path('entries/sell/property/land/details/<int:pk>/',sell_propperty_land_details, name='sell_propperty_land_details'),
    path('entries/sell/property/residential-building/details/<int:pk>/',sell_propperty_residential_building_details, name='sell_propperty_residential_building_details'),
    path('entries/sell/property/commercial-building/details/<int:pk>/',sell_propperty_commercial_building_details, name='sell_propperty_commercial_building_details'),
    # Edit--
    path('sell/property/land/edit/<int:pk>/',sell_propperty_land_edit, name='sell_propperty_land_edit'),
    path('sell/property/residential-building/edit/<int:pk>/',sell_propperty_residential_building_edit, name='sell_propperty_residential_building_edit'),
    path('sell/property/commercial-building/edit/<int:pk>/',sell_propperty_commercial_building_edit, name='sell_propperty_commercial_building_edit'),
    
    # =========Entries-RENTAL-Property=========
    # List--
    path('entries/rental/property/land/',pb_rental_property_land_view, name='pb_rental_property_land_view'),
    path('entries/rental/property/residential-building/',pb_rental_property_residential_building_view, name='pb_rental_property_residential_building_view'),
    path('entries/rental/property/commercial-building/',pb_rental_property_commercial_building_view, name='pb_rental_property_commercial_building_view'),
     # premium membership 
    path('premium/membership',pb_premium_membership, name='pb_premium_membership'),
    
    # Sell Property
    path('sell/property/select',pb_sell_property_select, name='pb_sell_property_select'),
    path('sell/property/land/create',pb_sell_land_property, name='pb_sell_land_property'),
    path('sell/property/residential-building/create',pb_sell_residential_building, name='pb_sell_residential_building'),
    path('sell/property/commercial-building/create',pb_sell_commercial_building, name='pb_sell_commercial_building'),
    path('sell/property/quick-entry',pb_sell_property_quick_entry, name='pb_sell_property_quick_entry'),

    # Rental ------
    path('create/rental/property/land',pb_create_rental_property_land, name='pb_create_rental_property_land'),
    path('create/rental/property/residential-building',pb_create_rental_property_residential_building, name='pb_create_rental_property_residential_building'),
    path('create/rental/property/commercial-building',pb_create_rental_property_commercial_building, name='pb_create_rental_property_commercial_building'),
]