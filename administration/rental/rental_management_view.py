from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages 
from .forms import RentalPropertyForm
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from Property.rental_models import *
from administration.property.manage_property_view import get_property_counts
from Property.location.location_models import *
# =============LIST=============
@login_required(login_url='admin_login')
def all_rental_land(request):
    rental_land = RentalProperty.objects.filter(land_category=True)
    context = get_property_counts()
    # ================= Text Fields =================
    selected_types = request.GET.getlist("types_of_land")
    selected_scopes = request.GET.getlist("scope_of_land")
    if request.GET.get("state"):
        rental_land = rental_land.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        rental_land = rental_land.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        rental_land = rental_land.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        rental_land = rental_land.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        rental_land = rental_land.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        rental_land = rental_land.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        rental_land = rental_land.filter(pincode__icontains=request.GET["pincode"])
    # ================= Select Fields =================
    if request.GET.get("rental_type"):
        rental_land = rental_land.filter(rental_type=request.GET["rental_type"])
    if request.GET.get("rent_amount_min"):
        rental_land = rental_land.filter(rent_amount__gte=request.GET["rent_amount_min"])
    if request.GET.get("rent_amount_max"):
        rental_land = rental_land.filter(rent_amount__lte=request.GET["rent_amount_max"])
    # ===================LAND=================r
    if request.GET.get("land_category_type"):
        rental_land = rental_land.filter(land_category_type=request.GET["land_category_type"])
    if request.GET.get("types_of_land"):
        rental_land = rental_land.filter(types_of_land__id__in=request.GET["types_of_land"])
    if request.GET.get("scope_of_land"):
        rental_land = rental_land.filter(scope_of_land__id__in=request.GET["scope_of_land"])
    context.update({
        'states': State.objects.all(),
        'districts': District.objects.all(),
        'taluks': Taluk.objects.all(),
        'panchayats': PanchayatOrMunicipalityOrCorporation.objects.all(),
        "types_of_land": TypesOfLand.objects.all(),
        "scopes_of_land": ScopeOfLand.objects.all(),
        "selected_types": selected_types,
        "selected_scopes": selected_scopes,
    })
    return render(request, 'rental/manage/all_rental_land.html', {'rental_land': rental_land, **context})
@login_required(login_url='admin_login')
def all_rental_residential_building(request):
    rental_residential_building = RentalProperty.objects.filter(residential_building=True)
    context = get_property_counts()
    if request.GET.get("state"):
        rental_residential_building = rental_residential_building.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        rental_residential_building = rental_residential_building.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        rental_residential_building = rental_residential_building.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        rental_residential_building = rental_residential_building.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        rental_residential_building = rental_residential_building.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        rental_residential_building = rental_residential_building.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        rental_residential_building = rental_residential_building.filter(pincode__icontains=request.GET["pincode"])
    # ================= Select Fields =================
    if request.GET.get("rental_type"):
        rental_residential_building = rental_residential_building.filter(rental_type=request.GET["rental_type"])
    if request.GET.get("rent_amount_min"):
        rental_residential_building = rental_residential_building.filter(rent_amount__gte=request.GET["rent_amount_min"])
    if request.GET.get("rent_amount_max"):
        rental_residential_building = rental_residential_building.filter(rent_amount__lte=request.GET["rent_amount_max"]) 
    # ===================RESIDENTIAL-BUILDING=================r 
    if request.GET.get("residential_building_type"):
        rental_residential_building = rental_residential_building.filter(residential_building_type=request.GET["residential_building_type"])
    if request.GET.get("bhk"):
        rental_residential_building = rental_residential_building.filter(bhk=request.GET["bhk"])
    if request.GET.get("bedrooms"):
        rental_residential_building = rental_residential_building.filter(bedrooms=request.GET["bedrooms"])
    if request.GET.get("bathrooms"):
        rental_residential_building = rental_residential_building.filter(bathrooms=request.GET["bathrooms"])
    if request.GET.get("kitchens"):
        rental_residential_building = rental_residential_building.filter(kitchens=request.GET["kitchens"])
    context.update({
        'states': State.objects.all(),
        'districts': District.objects.all(),
        'taluks': Taluk.objects.all(),
        'panchayats': PanchayatOrMunicipalityOrCorporation.objects.all(), 
    })
    return render(request, 'rental/manage/all_rental_residential_building.html', {'rental_residential_building': rental_residential_building, **context})
@login_required(login_url='admin_login')
def all_rental_commercial_building(request):
    rental_commercial_building = RentalProperty.objects.filter(commercial_building=True)
    context = get_property_counts()
    if request.GET.get("state"):
        rental_commercial_building = rental_commercial_building.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        rental_commercial_building = rental_commercial_building.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        rental_commercial_building = rental_commercial_building.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        rental_commercial_building = rental_commercial_building.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        rental_commercial_building = rental_commercial_building.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        rental_commercial_building = rental_commercial_building.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        rental_commercial_building = rental_commercial_building.filter(pincode__icontains=request.GET["pincode"])
    # ================= Select Fields =================
    if request.GET.get("rental_type"):
        rental_commercial_building = rental_commercial_building.filter(rental_type=request.GET["rental_type"])
    if request.GET.get("rent_amount_min"):
        rental_commercial_building = rental_commercial_building.filter(rent_amount__gte=request.GET["rent_amount_min"])
    if request.GET.get("rent_amount_max"):
        rental_commercial_building = rental_commercial_building.filter(rent_amount__lte=request.GET["rent_amount_max"]) 
    # ===================COMMERCIAL-BUILDING=================r 
    if request.GET.get("commercial_building_type"):
        rental_commercial_building = rental_commercial_building.filter(commercial_building_type=request.GET["commercial_building_type"])

    context.update({
        'states': State.objects.all(),
        'districts': District.objects.all(),
        'taluks': Taluk.objects.all(),
        'panchayats': PanchayatOrMunicipalityOrCorporation.objects.all(), 
    })
    return render(request, 'rental/manage/all_rental_commercial_building.html', {'rental_commercial_building': rental_commercial_building, **context})

# =============VIEW=============
@login_required(login_url='admin_login')
def rental_land_view(request,pk):
    rental_land = get_object_or_404(RentalProperty, id=pk)
    property_images = [
        rental_land.property_image,
        rental_land.property_image_1,
        rental_land.property_image_2,
        rental_land.property_image_3,
        rental_land.property_image_4,
        rental_land.property_image_5
    ]
    context = {
        'rental_land': rental_land,
        'property_images': property_images
    }
    return render(request, 'rental/manage/details/rental_land_details.html', context)
@login_required(login_url='admin_login')
def rental_residential_building_view(request,pk):
    rental_residential_building = get_object_or_404(RentalProperty, id=pk)
    property_images = [
        rental_residential_building.property_image,
        rental_residential_building.property_image_1,
        rental_residential_building.property_image_2,
        rental_residential_building.property_image_3,
        rental_residential_building.property_image_4,
        rental_residential_building.property_image_5
    ]
    interior_images = [
        rental_residential_building.interior_image,
        rental_residential_building.interior_image_1,
        rental_residential_building.interior_image_2
    ]
    exterior_images = [
        rental_residential_building.exterior_image,
        rental_residential_building.exterior_image_1,
        rental_residential_building.exterior_image_2
    ]
    context = {
        'rental_residential_building': rental_residential_building,
        'property_images': property_images,
        'interior_images': interior_images,
        'exterior_images': exterior_images
    }
    return render(request, 'rental/manage/details/rental_residential_building_details.html', context)
@login_required(login_url='admin_login')
def rental_commercial_building_view(request,pk):
    rental_commercial_building = get_object_or_404(RentalProperty, id=pk)
    property_images = [
        rental_commercial_building.property_image,
        rental_commercial_building.property_image_1,
        rental_commercial_building.property_image_2,
        rental_commercial_building.property_image_3,
        rental_commercial_building.property_image_4,
        rental_commercial_building.property_image_5
    ]
    interior_images = [
        rental_commercial_building.interior_image,
        rental_commercial_building.interior_image_1,
        rental_commercial_building.interior_image_2
    ]
    exterior_images = [
        rental_commercial_building.exterior_image,
        rental_commercial_building.exterior_image_1,
        rental_commercial_building.exterior_image_2
    ]
    context = {
        'rental_commercial_building': rental_commercial_building,
        'property_images': property_images,
        'interior_images': interior_images,
        'exterior_images': exterior_images
    }
    return render(request, 'rental/manage/details/rental_commercial_building_details.html', context)


# =============EDIT=============
@login_required(login_url='admin_login')
def rental_land_edit(request,pk):
    rental_land = RentalProperty.objects.get(id=pk)
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES, instance=rental_land)
        if form.is_valid():
            rental_instance = form.save(commit=False)
            rental_instance.land_category = True
            rental_instance.save()
            form.save_m2m()
            return redirect('all_rental_land')
    else:
        form = RentalPropertyForm(instance=rental_land)
    context = {
        'form': form,
        'rental_land': rental_land,
    }
    return render(request, 'rental/manage/edit/rental_land_edit.html', context)
@login_required(login_url='admin_login')
def rental_residential_building_edit(request,pk):
    rental_residential_building = RentalProperty.objects.get(id=pk)
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES, instance=rental_residential_building)
        if form.is_valid():
            rental_instance = form.save(commit=False)
            rental_instance.residential_building = True
            rental_instance.save()
            form.save_m2m()
            return redirect('all_rental_residential_building')
    else:
        form = RentalPropertyForm(instance=rental_residential_building)
    context = {
        'form': form,
        'rental_residential_building': rental_residential_building,
    }
    return render(request, 'rental/manage/edit/rental_residential_building_edit.html', context)
@login_required(login_url='admin_login')
def rental_commercial_building_edit(request,pk):
    rental_commercial_building = RentalProperty.objects.get(id=pk)
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES, instance=rental_commercial_building)
        if form.is_valid():
            rental_instance = form.save(commit=False)
            rental_instance.commercial_building = True
            rental_instance.save()
            form.save_m2m()
            return redirect('all_rental_commercial_building')
    else:
        form = RentalPropertyForm(instance=rental_commercial_building)
    context = {
        'form': form,
        'rental_commercial_building': rental_commercial_building,
    }
    return render(request, 'rental/manage/edit/rental_commercial_building_edit.html', context)