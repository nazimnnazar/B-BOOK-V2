from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from Property.models import *
from Property.rental_models import *
from django.core.paginator import Paginator   
from django.db.models import Prefetch
from staff_app.property.forms import *

def get_staff_property_counts(staff_user): 
    # Total Count
    allocated_property_count = Property.objects.filter(
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    # Category Count
    allocated_land_count = Property.objects.filter(
        land_category=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    allocated_residential_building_count = Property.objects.filter(
        residential_building=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    allocated_commercial_building_count = Property.objects.filter(
        commercial_building=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    # Rental Count
    allocated_rental_land_count = RentalProperty.objects.filter(
        land_category=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    allocated_rental_residential_building_count = RentalProperty.objects.filter(
        residential_building=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    allocated_rental_commercial_building_count = RentalProperty.objects.filter(
        commercial_building=True,
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count() 
    staff_entry_count = Property.objects.filter(
        staff_coordinator=staff_user
    ).count()
    # ---------------- Verification Pending Count ----------------
    verification_pending_count = Property.objects.filter(
        approvals='VERIFICATION_PENDING',
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    return {
        'allocated_property_count': allocated_property_count,
        'staff_entry_count': staff_entry_count,
        'land_count': allocated_land_count,
        'residential_count': allocated_residential_building_count,
        'commercial_count': allocated_commercial_building_count,
        'rental_land_count': allocated_rental_land_count,
        'rental_residential_count': allocated_rental_residential_building_count,
        'rental_commercial_count': allocated_rental_commercial_building_count,
        'verification_pending_count': verification_pending_count,  # <-- new

    }


# =======LIST ALL PROPERTY========== 
# Helper function for fetching properties
def get_staff_properties(request, property_type):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return None, None

    counts = get_staff_property_counts(staff_user)

    if property_type == "land":
        qs = (
            Property.objects.filter(
                land_category=True,
                panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
            )
            .prefetch_related("scope_of_land", "types_of_land")
            .only(
                "id",
                "created_at",
                "approvals",
                "cent",
                "road_width_feet",
                "property_price_per_cent",
                "property_total_price",
                "pincode",
                "post",
                "land_category_type", 
            )
            .order_by("-created_at")
        )
        CHOICES = dict(Property.LandCategory.choices)
        data_list = []
        for prop in qs:
            data_list.append({
                "id": prop.id,
                "cent": prop.cent,
                "road_width_feet": prop.road_width_feet,
                "property_price_per_cent": prop.property_price_per_cent,
                "property_total_price": prop.property_total_price,
                "pincode": prop.pincode,
                "post": prop.post, 
                "land_category_type_display": CHOICES.get(prop.land_category_type, "❌"),
                "scope_of_land_display": ", ".join(s.name for s in prop.scope_of_land.all()) or "❌",
                "types_of_land_display": ", ".join(t.name for t in prop.types_of_land.all()) or "❌",
                "approvals": prop.approvals,
            })
        return counts, data_list

    elif property_type == "residential":
        qs = Property.objects.filter(
            residential_building=True,
            panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
        ).values(
            "id",
            "cent",
            "road_width_feet",
            "property_price_per_cent",
            "property_total_price",
            "pincode",
            "post",
            "residential_building_type",
            "bhk",
            "bedrooms",
            "bathrooms",
            "kitchens",
            "dining_hall",
            "hall", 
            "approvals",
        ).order_by("-created_at")
        CHOICES = dict(Property.ResidentialBuildingType.choices)
        for resi in qs:
            resi["residential_building_type_display"] = CHOICES.get(resi["residential_building_type"], "❌")
        return counts, qs
    elif property_type == "commercial":
        qs = Property.objects.filter(
            commercial_building=True,
            panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
        ).values(
            "id",
            "cent",
            "road_width_feet",
            "property_price_per_cent",
            "property_total_price",
            "pincode",
            "post",
            "commercial_building_type", 
            "approvals",
        ).order_by("-created_at")
        CHOICES = dict(Property.CommercialBuildingType.choices)
        for com_build in qs:
            com_build["commercial_building_type_display"] = CHOICES.get(com_build["commercial_building_type"], "❌")
        return counts, qs
    return counts, []

# Pagination helper
def paginate_queryset(request, queryset, per_page=10):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return page_obj

from django.views.decorators.http import require_POST
@login_required(login_url='staff_login')
@require_POST
def update_property_approval(request):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return redirect("staff_login")
    property_id = request.POST.get("property_id")
    new_status = request.POST.get("approvals")
    property_instance = get_object_or_404(Property, id=property_id)
    # Extra permission check
    if property_instance.panchayat_or_municipality_or_corporation not in staff_user.permitted_panchayats.all():
        messages.error(request, "You do not have permission to update this property.")
        return redirect(request.META.get("HTTP_REFERER", "allocated_all_land"))

    property_instance.approvals = new_status
    property_instance.save()
    messages.success(request, f"Property approval updated to {new_status}.")
    return redirect(request.META.get("HTTP_REFERER", "allocated_all_land"))

# ======================== Views ========================

@login_required(login_url='staff_login')
def allocated_all_land(request):
    counts, data_list = get_staff_properties(request, "land")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_land": paginate_queryset(request, data_list),
        "active_tab": "land",
    }
    return render(request, "staff/property/manage/all_land.html", context)


@login_required(login_url='staff_login')
def all_residential_building(request):
    counts, data_list = get_staff_properties(request, "residential")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_residential_building": paginate_queryset(request, data_list),
        "active_tab": "residential",
    }
    return render(request, "staff/property/manage/all_residential_building.html", context)

@login_required(login_url='staff_login')
def all_commercial_building(request):
    counts, data_list = get_staff_properties(request, "commercial")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_commercial_building": paginate_queryset(request, data_list),
        "active_tab": "commercial",
    }
    return render(request, "staff/property/manage/all_commercial_building.html", context)

# =======VIEW==========
from staff_app.property.forms import *

@login_required(login_url='staff_login')
def staff_allocated_property_details(request, pk):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return redirect("staff_login")

    property_instance = get_object_or_404(Property, id=pk)

    context = {
        "property": property_instance,
        "images": property_instance.general_images.all(),   
        "nearby_towns": property_instance.nearby_towns.all(),
        "nearby_buses": property_instance.nearby_bus_stops.all(),
        "amenities": getattr(property_instance, "within_amenities", None),
        "more_details": getattr(property_instance, "property_more_details", None),
        "ownership": getattr(property_instance, "ownership", None),
    }
    return render(request, "staff/property/manage/view/staff_allocated_property_details.html", context)



