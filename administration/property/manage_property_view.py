from django.shortcuts import render,get_object_or_404,redirect
from Property.models import * 
from .forms import PropertyForm
from django.db.models import Q
from django.contrib.auth.decorators import login_required 
from django.shortcuts import redirect
from user_auth.models import *
from django.contrib import messages
from administration.activity.log_activity import log_activity 


def get_property_counts():
    return {
        # =======Sell-Property=======
        "residential_count": Property.objects.filter(residential_building=True).count(),
        "land_count": Property.objects.filter(land_category=True).count(),  
        "commercial_count": Property.objects.filter(commercial_building=True).count(),
        # =======Rental=======
        "rental_count": RentalProperty.objects.filter(land_category=True).count(),
        "residential_rental_count": RentalProperty.objects.filter(residential_building=True).count(),
        "commercial_rental_count": RentalProperty.objects.filter(commercial_building=True).count(),
    }

# ====================Land-Category====================
@login_required(login_url='admin_login')
def all_land(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "all_land", request)  
    context = get_property_counts()
    # ======SEARCH======= 
    lands = Property.objects.filter(land_category=True)
    # ================= Numeric Filters =================
    selected_types = request.GET.getlist("types_of_land")
    selected_scopes = request.GET.getlist("scope_of_land")
    if request.GET.get("min_price_per_cent"):
        lands = lands.filter(property_price_per_cent__gte=request.GET["min_price_per_cent"])
    if request.GET.get("max_price_per_cent"):
        lands = lands.filter(property_price_per_cent__lte=request.GET["max_price_per_cent"])
    if request.GET.get("min_total_price"):
        lands = lands.filter(property_total_price__gte=request.GET["min_total_price"])
    if request.GET.get("max_total_price"):
        lands = lands.filter(property_total_price__lte=request.GET["max_total_price"])
    if request.GET.get("min_cent"):
        lands = lands.filter(cent__gte=request.GET["min_cent"])
    if request.GET.get("max_cent"):
        lands = lands.filter(cent__lte=request.GET["max_cent"])
    if request.GET.get("min_sqft"):
        lands = lands.filter(square_feet__gte=request.GET["min_sqft"])
    if request.GET.get("max_sqft"):
        lands = lands.filter(square_feet__lte=request.GET["max_sqft"])
    if request.GET.get("min_road_width"):
        lands = lands.filter(road_width_feet__gte=request.GET["min_road_width"])
    if request.GET.get("max_road_width"):
        lands = lands.filter(road_width_feet__lte=request.GET["max_road_width"])

    # ================= Select Fields =================
    if selected_types:
        lands = lands.filter(types_of_land__id__in=selected_types).distinct()
    if selected_scopes:
        lands = lands.filter(scope_of_land__id__in=selected_scopes).distinct()
    if request.GET.get("land_category_type"):
        lands = lands.filter(land_category_type=request.GET["land_category_type"])

    # ================= Text Fields =================
    if request.GET.get("state"):
        lands = lands.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        lands = lands.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        lands = lands.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        lands = lands.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        lands = lands.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        lands = lands.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        lands = lands.filter(pincode__icontains=request.GET["pincode"])
    # ================= Context =================
    # ----------------- Context -----------------
    context.update({
        "lands": lands,
        "districts": District.objects.all(),
        "states": State.objects.all(),
        "taluks": Taluk.objects.all(),
        "panchayats": PanchayatOrMunicipalityOrCorporation.objects.all(),
        "types_of_land": TypesOfLand.objects.all(),
        "scopes_of_land": ScopeOfLand.objects.all(),
        "selected_types": selected_types,
        "selected_scopes": selected_scopes,
    })
    return render(request, "property/manage/all_land.html", context)
@login_required(login_url='admin_login')
def land_view(request, pk):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "land_view", request)  

    land = get_object_or_404(Property, pk=pk, land_category=True)
    property_images = [
        land.property_image,
        land.property_image_1,
        land.property_image_2,
        land.property_image_3,
        land.property_image_4,
        land.property_image_5
    ]
    context = {
        'land': land,
        'property_images': property_images

    }
    return render(request, 'property/manage/details/land_details.html', context)
@login_required(login_url='admin_login')
def land_edit(request, pk):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "land_edit", request)  
    land = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=land)
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.land_category = True   
            property_instance.save()
            form.save_m2m()
            return redirect('all_land')
    else:
        form = PropertyForm(instance=land)
    
    context = {
        'form': form,
        'land': land,
    }
    return render(request, 'property/manage/edit/land_edit.html', context)

# ====================Residential-Building====================
@login_required(login_url='admin_login')
def all_residential_building(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')

    log_activity(request.user, "all_residential_building", request)  
    context = get_property_counts()
    residential_building = Property.objects.filter(residential_building=True)

    # ===============================
    # Price and size filters
    if request.GET.get("min_price_per_cent"):
        residential_building = residential_building.filter(property_price_per_cent__gte=request.GET["min_price_per_cent"])
    if request.GET.get("max_price_per_cent"):
        residential_building = residential_building.filter(property_price_per_cent__lte=request.GET["max_price_per_cent"])
    if request.GET.get("min_total_price"):
        residential_building = residential_building.filter(property_total_price__gte=request.GET["min_total_price"])
    if request.GET.get("max_total_price"):
        residential_building = residential_building.filter(property_total_price__lte=request.GET["max_total_price"])
    if request.GET.get("min_cent"):
        residential_building = residential_building.filter(cent__gte=request.GET["min_cent"])
    if request.GET.get("max_cent"):
        residential_building = residential_building.filter(cent__lte=request.GET["max_cent"])
    if request.GET.get("min_sqft"):
        residential_building = residential_building.filter(square_feet__gte=request.GET["min_sqft"])
    if request.GET.get("max_sqft"):
        residential_building = residential_building.filter(square_feet__lte=request.GET["max_sqft"])
    if request.GET.get("min_road_width"):
        residential_building = residential_building.filter(road_width_feet__gte=request.GET["min_road_width"])
    if request.GET.get("max_road_width"):
        residential_building = residential_building.filter(road_width_feet__lte=request.GET["max_road_width"])

    # ===============================
    # Location filters
    if request.GET.get("state"):
        residential_building = residential_building.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        residential_building = residential_building.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        residential_building = residential_building.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        residential_building = residential_building.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        residential_building = residential_building.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        residential_building = residential_building.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        residential_building = residential_building.filter(pincode__icontains=request.GET["pincode"])

    # ===============================
    # New Residential Building fields filters
    if request.GET.get("residential_building_type"):
        residential_building = residential_building.filter(residential_building_type=request.GET["residential_building_type"])
    if request.GET.get("bhk"):
        residential_building = residential_building.filter(bhk=request.GET["bhk"])
    if request.GET.get("bedrooms"):
        residential_building = residential_building.filter(bedrooms=request.GET["bedrooms"])
    if request.GET.get("bathrooms"):
        residential_building = residential_building.filter(bathrooms=request.GET["bathrooms"])
    if request.GET.get("kitchens"):
        residential_building = residential_building.filter(kitchens=request.GET["kitchens"])

    # ===============================
    context.update({
        "residential_building": residential_building,
        "districts": District.objects.all(),
        "states": State.objects.all(),
        "taluks": Taluk.objects.all(),
        "panchayats": PanchayatOrMunicipalityOrCorporation.objects.all(),
    })
    return render(request, "property/manage/all_residential_building.html", context)
@login_required(login_url='admin_login')
def residential_building_view(request, pk): 
    log_activity(request.user, "residential_building_view", request)  
    residential_building = get_object_or_404(Property, pk=pk, residential_building=True)
    property_images = [
        residential_building.property_image,
        residential_building.property_image_1,
        residential_building.property_image_2,
        residential_building.property_image_3,
        residential_building.property_image_4,
        residential_building.property_image_5
    ]
    interior_images = [
        residential_building.interior_image,
        residential_building.interior_image_1,
        residential_building.interior_image_2
    ]
    exterior_images = [
        residential_building.exterior_image,
        residential_building.exterior_image_1,
        residential_building.exterior_image_2
    ]
    floor_plan_layout = [
        residential_building.floor_plan_layout,
        residential_building.floor_plan_layout_1,
        residential_building.floor_plan_layout_2
    ]
    blueprint_sketch = [
        residential_building.blueprint_sketch,
        residential_building.blueprint_sketch_1,
        residential_building.blueprint_sketch_2
    ]
    context = {
        'residential_building': residential_building,
        'property_images': property_images,
        'interior_images': interior_images,
        'exterior_images': exterior_images,
        'floor_plan_layout': floor_plan_layout,
        'blueprint_sketch': blueprint_sketch
    }
    return render(request, 'property/manage/details/residential_building_details.html', context)
@login_required(login_url='admin_login')
def residential_building_edit(request, pk):
    log_activity(request.user, "residential_building_edit", request)  
    residential_building = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=residential_building)
        
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.residential_building = True   
            property_instance.save()
            form.save_m2m()
            return redirect('all_residential_building')
    else:
        form = PropertyForm(instance=residential_building)
    
    context = {
        'form': form,
        'residential_building': residential_building,
    }
    return render(request, 'property/manage/edit/residential_building_edit.html', context)

# ====================Commercial-Building====================
@login_required(login_url='admin_login')
def all_commercial_building(request):
    log_activity(request.user, "all_commercial_building", request)   
    context = get_property_counts()
    commercial_buildings = Property.objects.filter(commercial_building=True)
    # ===============================
    # Price and size filters
    if request.GET.get("min_price_per_cent"):
        commercial_buildings = commercial_buildings.filter(property_price_per_cent__gte=request.GET["min_price_per_cent"])
    if request.GET.get("max_price_per_cent"):
        commercial_buildings = commercial_buildings.filter(property_price_per_cent__lte=request.GET["max_price_per_cent"])
    if request.GET.get("min_total_price"):
        commercial_buildings = commercial_buildings.filter(property_total_price__gte=request.GET["min_total_price"])
    if request.GET.get("max_total_price"):
        commercial_buildings = commercial_buildings.filter(property_total_price__lte=request.GET["max_total_price"])
    if request.GET.get("min_cent"):
        commercial_buildings = commercial_buildings.filter(cent__gte=request.GET["min_cent"])
    if request.GET.get("max_cent"):
        commercial_buildings = commercial_buildings.filter(cent__lte=request.GET["max_cent"])
    if request.GET.get("min_sqft"):
        commercial_buildings = commercial_buildings.filter(square_feet__gte=request.GET["min_sqft"])
    if request.GET.get("max_sqft"):
        commercial_buildings = commercial_buildings.filter(square_feet__lte=request.GET["max_sqft"])
    if request.GET.get("min_road_width"):
        commercial_buildings = commercial_buildings.filter(road_width_feet__gte=request.GET["min_road_width"])
    if request.GET.get("max_road_width"):
        commercial_buildings = commercial_buildings.filter(road_width_feet__lte=request.GET["max_road_width"])
    # ===============================
    # Location filters
    if request.GET.get("state"):
        commercial_buildings = commercial_buildings.filter(state_id=request.GET["state"])
    if request.GET.get("district"):
        commercial_buildings = commercial_buildings.filter(district_id=request.GET["district"])
    if request.GET.get("taluk"):
        commercial_buildings = commercial_buildings.filter(taluk_id=request.GET["taluk"])
    if request.GET.get("panchayat"):
        commercial_buildings = commercial_buildings.filter(panchayat_or_municipality_or_corporation_id=request.GET["panchayat"])
    if request.GET.get("place"):
        commercial_buildings = commercial_buildings.filter(place__icontains=request.GET["place"])
    if request.GET.get("post"):
        commercial_buildings = commercial_buildings.filter(post__icontains=request.GET["post"])
    if request.GET.get("pincode"):
        commercial_buildings = commercial_buildings.filter(pincode__icontains=request.GET["pincode"])
    # ============================
    if request.GET.get("commercial_building_type"):
        commercial_buildings = commercial_buildings.filter(commercial_building_type=request.GET["commercial_building_type"]) 
    context.update({
        "commercial_buildings": commercial_buildings,
        "districts": District.objects.all(),
        "states": State.objects.all(),
        "taluks": Taluk.objects.all(),
        "panchayats": PanchayatOrMunicipalityOrCorporation.objects.all(),
    })
    return render(request, 'property/manage/all_commercial_building.html', context)
@login_required(login_url='admin_login')
def commercial_building_view(request, pk): 
    log_activity(request.user, "commercial_building_view", request)  
    commercial_building = get_object_or_404(Property, pk=pk, commercial_building=True)
    property_images = [
        commercial_building.property_image,
        commercial_building.property_image_1,
        commercial_building.property_image_2,
        commercial_building.property_image_3,
        commercial_building.property_image_4,
        commercial_building.property_image_5
    ]
    blueprint_sketch = [
        commercial_building.blueprint_sketch,
        commercial_building.blueprint_sketch_1,
        commercial_building.blueprint_sketch_2
    ]
    context = {
        'commercial_building': commercial_building,
        'property_images': property_images,
        'blueprint_sketch':blueprint_sketch

    }
    return render(request, 'property/manage/details/commercial_building_details.html', context)
@login_required(login_url='admin_login')
def commercial_building_edit(request, pk):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "commercial_building_edit", request)  
    commercial_building = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=commercial_building)
        
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.commercial_building = True   
            property_instance.save()
            form.save_m2m()
            return redirect('all_commercial_building')
    else:
        form = PropertyForm(instance=commercial_building)
    
    context = {
        'form': form,
        'commercial_building': commercial_building,
    }
    return render(request, 'property/manage/edit/commercial_building_edit.html', context)



@login_required(login_url='admin_login')
def property_header_nav(request):
    lands = Property.objects.filter(land_category=True)
    residential_buildings = Property.objects.filter(residential_building=True) 

    land_count = lands.count()
    residential_count = residential_buildings.count() 

    context = { 
        'land_count': land_count,
        'residential_count': residential_count, 
    }
    return render(request, 'property/manage/property_header_nav.html', context)