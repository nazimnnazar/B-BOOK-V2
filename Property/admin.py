from django.contrib import admin
from .models import *
from .rental_models import RentalProperty
from .property_models.land_models import TypesOfLand, ScopeOfLand
from .property_models.main_models import *  
from .location.location_models import *

admin.site.register(Property)
admin.site.register(TypesOfLand)
admin.site.register(ScopeOfLand) 
admin.site.register(WithIn2KMRadius)
admin.site.register(WithIn5KMRadius)
admin.site.register(WithIn10KMRadius)
admin.site.register(WaterSource)
admin.site.register(ElectricitySource)
admin.site.register(ViewPoint)
admin.site.register(TypesOfSoil)
admin.site.register(PropertyIndication) 
admin.site.register(RentalProperty) 

admin.site.register(Country)
admin.site.register(State)
admin.site.register(District)
admin.site.register(Taluk)
admin.site.register(PanchayatOrMunicipalityOrCorporation)

admin.site.register(PropertyNearbyTown)
admin.site.register(PropertyNearbyBusStop)
admin.site.register(PropertyAmenities)
admin.site.register(PropertyMoreDetails)
admin.site.register(Ownership)

admin.site.register(PropertyImage)