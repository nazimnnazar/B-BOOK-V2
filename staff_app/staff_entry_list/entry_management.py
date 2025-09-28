from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from Property.models import Property
from Property.rental_models import RentalProperty
from user_auth.models import StaffCoordinator
from django.core.paginator import Paginator

def get_staff_entry_property_counts(staff_user): 
    # Staff properties
    allocated_property_count = Property.objects.filter(staff_coordinator=staff_user).count()
    
    allocated_land_count = Property.objects.filter(
        staff_coordinator=staff_user,
        land_category=True
    ).count()
    
    allocated_residential_building_count = Property.objects.filter(
        staff_coordinator=staff_user,
        residential_building=True
    ).count()
    
    allocated_commercial_building_count = Property.objects.filter(
        staff_coordinator=staff_user,
        commercial_building=True
    ).count()
    
    # Staff rental properties (if you have a RentalProperty model)
    allocated_rental_land_count = RentalProperty.objects.filter(
        staff_coordinator=staff_user,
        land_category=True
    ).count()
    
    allocated_rental_residential_building_count = RentalProperty.objects.filter(
        staff_coordinator=staff_user,
        residential_building=True
    ).count()
    
    allocated_rental_commercial_building_count = RentalProperty.objects.filter(
        staff_coordinator=staff_user,
        commercial_building=True
    ).count()

    return {
        'allocated_property_count': allocated_property_count,
        'staff_entry_count': allocated_property_count,  # total staff entries
        'land_count': allocated_land_count,
        'residential_count': allocated_residential_building_count,
        'commercial_count': allocated_commercial_building_count,
        'rental_land_count': allocated_rental_land_count,
        'rental_residential_count': allocated_rental_residential_building_count,
        'rental_commercial_count': allocated_rental_commercial_building_count,
    }



# ===== Helper to get staff user =====
def get_staff_user(request):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return None
    return staff_user
 
# ===== LIST STAFF PROPERTIES =====
def get_staff_entry_list(request, property_type):
    staff_user = get_staff_user(request)
    if not staff_user:
        return None, None

    counts = get_staff_entry_property_counts(staff_user)

    data_list = []

    if property_type == "land":
        qs = Property.objects.filter(
            land_category=True,
            staff_coordinator=staff_user
        ).prefetch_related("scope_of_land", "types_of_land").only(
            "id", "created_at", "approvals", "cent", "road_width_feet",
            "property_price_per_cent", "property_total_price",
            "pincode", "post", "land_category_type", 
        ).order_by("-created_at")

        CHOICES = dict(Property.LandCategory.choices)

        for prop in qs:
            data_list.append({
                "id": prop.id,
                "created_at": prop.created_at,
                "approvals": prop.approvals,
                "cent": prop.cent,
                "road_width_feet": prop.road_width_feet,
                "property_price_per_cent": prop.property_price_per_cent,
                "property_total_price": prop.property_total_price,
                "pincode": prop.pincode,
                "post": prop.post,
                "land_category_type_display": CHOICES.get(prop.land_category_type, "❌"),
                "scope_of_land_display": ", ".join([s.name for s in prop.scope_of_land.all()]) or "❌",
                "types_of_land_display": ", ".join([t.name for t in prop.types_of_land.all()]) or "❌",
            })

    elif property_type == "residential":
        qs = Property.objects.filter(
            residential_building=True,
            staff_coordinator=staff_user
        )
        CHOICES = dict(Property.ResidentialBuildingType.choices)

        for prop in qs:
            data_list.append({
                "id": prop.id,
                "created_at": prop.created_at,
                "approvals": prop.approvals,
                "cent": prop.cent,
                "road_width_feet": prop.road_width_feet,
                "property_price_per_cent": prop.property_price_per_cent,
                "property_total_price": prop.property_total_price,
                "pincode": prop.pincode,
                "post": prop.post,
                "residential_building_type_display": CHOICES.get(prop.residential_building_type, "❌"),
                "bhk": prop.bhk,
                "bedrooms": prop.bedrooms,
                "bathrooms": prop.bathrooms,
                "kitchens": prop.kitchens,
                "dining_hall": prop.dining_hall,
                "hall": prop.hall, 
            })

    elif property_type == "commercial":
        qs = Property.objects.filter(
            commercial_building=True,
            staff_coordinator=staff_user
        )
        CHOICES = dict(Property.CommercialBuildingType.choices)

        for prop in qs:
            data_list.append({
                "id": prop.id,
                "created_at": prop.created_at,
                "approvals": prop.approvals,
                "cent": prop.cent,
                "road_width_feet": prop.road_width_feet,
                "property_price_per_cent": prop.property_price_per_cent,
                "property_total_price": prop.property_total_price,
                "pincode": prop.pincode,
                "post": prop.post,
                "commercial_building_type_display": CHOICES.get(prop.commercial_building_type, "❌"), 
            })

    return counts, data_list

# ===== PAGINATION HELPER =====
def paginate_queryset(request, queryset, per_page=100):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return page_obj

# ===== STAFF ENTRY LIST VIEWS =====
@login_required(login_url='staff_login')
def staff_entry_list_land(request):
    counts, data_list = get_staff_entry_list(request, "land")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_land": paginate_queryset(request, data_list),
        "active_tab": "land",
    }
    return render(request, "staff/staff_entry_list/sell/all_land.html", context)

@login_required(login_url='staff_login')
def staff_entry_list_residential(request):
    counts, data_list = get_staff_entry_list(request, "residential")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_residential": paginate_queryset(request, data_list),
        "active_tab": "residential",
    }
    return render(request, "staff/staff_entry_list/sell/all_residential.html", context)

@login_required(login_url='staff_login')
def staff_entry_list_commercial(request):
    counts, data_list = get_staff_entry_list(request, "commercial")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_commercial": paginate_queryset(request, data_list),
        "active_tab": "commercial",
    }
    return render(request, "staff/staff_entry_list/sell/all_commercial.html", context)

# ████████████████████████████████████████████████████████████████████████████████████████████████████████
# █████                                 Rental Property Entry List                                   █████
# ████████████████████████████████████████████████████████████████████████████████████████████████████████
def get_staff_rental_properties(request, property_type):
    """
    Get staff rental properties by type (land, residential, commercial)
    """
    staff_user = get_staff_user(request)
    if not staff_user:
        return None, None

    counts = get_staff_entry_property_counts(staff_user)
    data_list = []

    # Map your property_type to rental type
    mapping = {
        "rental_land": ("land_category", RentalProperty.LandCategory),
        "rental_residential": ("residential_building", RentalProperty.ResidentialBuildingType),
        "rental_commercial": ("commercial_building", RentalProperty.CommercialBuildingType),
    }

    if property_type not in mapping:
        return counts, []

    field_name, choices_class = mapping[property_type]

    qs = RentalProperty.objects.filter(
        **{field_name: True},
        staff_coordinator=staff_user
    ).prefetch_related("scope_of_land", "types_of_land").only(
        "id",
        "pincode",
        "post",
        "owner_full_name",
        "rent_amount",
        f"{field_name}_type" if field_name != "land_category" else "land_category_type",
        "bedrooms",
        "bathrooms",
    ).order_by("-id")

    CHOICES = dict(choices_class.choices)

    for prop in qs:
        item = {
            "id": prop.id,
            "pincode": getattr(prop, "pincode", "❌"),
            "post": getattr(prop, "post", "❌"),
            "owner_full_name": getattr(prop, "owner_full_name", "❌"),
            "rent_amount": getattr(prop, "rent_amount", 0),
        }

        if field_name == "land_category":
            item["land_category_type_display"] = CHOICES.get(prop.land_category_type, "❌")
            item["scope_of_land_display"] = ", ".join(s.name for s in prop.scope_of_land.all()) or "❌"
            item["types_of_land_display"] = ", ".join(t.name for t in prop.types_of_land.all()) or "❌"
        elif field_name == "residential_building":
            item["residential_building_type_display"] = CHOICES.get(prop.residential_building_type, "❌")
            item["bedrooms"] = getattr(prop, "bedrooms", "❌")
            item["bathrooms"] = getattr(prop, "bathrooms", "❌")
        elif field_name == "commercial_building":
            item["commercial_building_type_display"] = CHOICES.get(prop.commercial_building_type, "❌")

        data_list.append(item)

    return counts, data_list

@login_required(login_url='staff_login')
def staff_entry_list_rental_land(request):
    counts, data_list = get_staff_rental_properties(request, "rental_land")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_rental_land": paginate_queryset(request, data_list),
        "active_tab": "rental_land",
    }
    return render(request, "staff/staff_entry_list/rent/all_rental_land.html", context)

@login_required(login_url='staff_login')
def staff_entry_list_rental_residential(request):
    counts, data_list = get_staff_rental_properties(request, "rental_residential")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_rental_residential": paginate_queryset(request, data_list),
        "active_tab": "rental_residential",
    }
    return render(request, "staff/staff_entry_list/rent/all_rental_residential.html", context)

@login_required(login_url='staff_login')
def staff_entry_list_rental_commercial(request):
    counts, data_list = get_staff_rental_properties(request, "rental_commercial")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "entry_all_rental_commercial": paginate_queryset(request, data_list),
        "active_tab": "rental_commercial",
    }
    return render(request, "staff/staff_entry_list/rent/all_rental_commercial.html", context)
