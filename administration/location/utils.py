# location/utils.py
from Property.models import Country, State, District, Taluk, PanchayatOrMunicipalityOrCorporation

def get_location_counts():
    return {
        "country_count": Country.objects.count(),
        "state_count": State.objects.count(),
        "districts_count": District.objects.count(),
        "taluks_count": Taluk.objects.count(),
        "panchayats_count": PanchayatOrMunicipalityOrCorporation.objects.count(),
    }
