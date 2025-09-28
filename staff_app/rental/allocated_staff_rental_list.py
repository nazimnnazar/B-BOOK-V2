from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from Property.rental_models import RentalProperty
from staff_app.property.allocated_manage_property import *
from django.core.paginator import Paginator
from staff_app.rental.forms import StaffRentalPropertyForm 

# ======= HELPER: GET STAFF USER =======
def get_staff_user(request):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return None
    return staff_user

# ======= HELPER: FETCH RENTAL PROPERTIES ========
def get_staff_rental_properties(request, property_type):
    staff_user = get_staff_user(request)
    if not staff_user:
        return None, None 
    counts = get_staff_property_counts(staff_user)
    if property_type == "land":
        qs = (
            RentalProperty.objects.filter(
                land_category=True,
                panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
            )
            .prefetch_related("scope_of_land", "types_of_land")
            .only(
                "id", 
                "pincode",
                "post",
                "land_category_type",
                "owner_full_name",
                "rent_amount",
            )
            .order_by("-id")
        )
        CHOICES = dict(RentalProperty.LandCategory.choices)
        data_list = []
        for prop in qs:
            data_list.append({
                "id": prop.id, 
                "pincode": getattr(prop, "pincode", "❌"),
                "post": getattr(prop, "post", "❌"),
                "owner_full_name": getattr(prop, "owner_full_name", "❌"),
                "land_category_type_display": CHOICES.get(prop.land_category_type, "❌"),
                "scope_of_land_display": ", ".join(s.name for s in prop.scope_of_land.all()) or "❌",
                "types_of_land_display": ", ".join(t.name for t in prop.types_of_land.all()) or "❌",
                "rent_amount": getattr(prop, "rent_amount", 0),
            })
        return counts, data_list
    elif property_type == "residential":
        qs = RentalProperty.objects.filter(
            residential_building=True,
            panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
        ).only(
            "id", 
            "pincode",
            "post",
            "residential_building_type",
            "bedrooms",
            "bathrooms",
            "rent_amount",
            "owner_full_name",
        ).order_by("-id")
        CHOICES = dict(RentalProperty.ResidentialBuildingType.choices)
        data_list = []
        for prop in qs:
            data_list.append({
                "id": prop.id, 
                "pincode": getattr(prop, "pincode", "❌"),
                "post": getattr(prop, "post", "❌"),
                "owner_full_name": getattr(prop, "owner_full_name", "❌"),
                "residential_building_type_display": CHOICES.get(prop.residential_building_type, "❌"),
                "bedrooms": getattr(prop, "bedrooms", "❌"),
                "bathrooms": getattr(prop, "bathrooms", "❌"),
                "rent_amount": getattr(prop, "rent_amount", 0),
            })
        return counts, data_list

    elif property_type == "commercial":
        qs = RentalProperty.objects.filter(
            commercial_building=True,
            panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all(),
        ).only(
            "id", 
            "pincode",
            "post",
            "commercial_building_type",
            "rent_amount",
            "owner_full_name",
        ).order_by("-id")
        CHOICES = dict(RentalProperty.CommercialBuildingType.choices)
        data_list = []
        for prop in qs:
            data_list.append({
                "id": prop.id, 
                "pincode": getattr(prop, "pincode", "❌"),
                "post": getattr(prop, "post", "❌"),
                "owner_full_name": getattr(prop, "owner_full_name", "❌"),
                "commercial_building_type_display": CHOICES.get(prop.commercial_building_type, "❌"),
                "rent_amount": getattr(prop, "rent_amount", 0),
            })
        return counts, data_list
    return counts, []

# ======= PAGINATION HELPER =======
def paginate_queryset(request, queryset, per_page=10):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return page_obj

@login_required(login_url='staff_login')
def staff_allocated_all_rental_land(request):
    counts, data_list = get_staff_rental_properties(request, "land")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_rental_land": paginate_queryset(request, data_list),
        "active_tab": "land",
    }
    return render(request, "staff/rental/manage/allocated_all_rental_land.html", context)

@login_required(login_url='staff_login')
def staff_allocated_all_rental_residential_building(request):
    counts, data_list = get_staff_rental_properties(request, "residential")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_rental_residential_building": paginate_queryset(request, data_list),
        "active_tab": "residential",
    }
    return render(request, "staff/rental/manage/allocated_all_rental_residential_building.html", context)

@login_required(login_url='staff_login')
def staff_allocated_all_rental_commercial_building(request):
    counts, data_list = get_staff_rental_properties(request, "commercial")
    if counts is None:
        return redirect("staff_login")
    context = {
        **counts,
        "allocated_all_rental_commercial_building": paginate_queryset(request, data_list),
        "active_tab": "commercial",
    }
    return render(request, "staff/rental/manage/allocated_all_rental_commercial_building.html", context)

# ===============+VIEW==================
@login_required(login_url='staff_login')
def staff_rental_property_details(request,pk):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return redirect("staff_login")
    allocated_property = get_object_or_404(
        RentalProperty,
        id=pk, 
    )
    property_images = [
        allocated_property.property_image,
        allocated_property.property_image_1,
        allocated_property.property_image_2,
        allocated_property.property_image_3,
        allocated_property.property_image_4,
        allocated_property.property_image_5
    ]
    context = {
        'property': allocated_property,
        'property_images': property_images
    }
    return render(request, 'staff/rental/manage/view/allocated_all_rental_property_details.html', context)

# ===============+EDIT==================
def _handle_staff_rental_edit(request, pk, flag_name, redirect_url, template_name, context_key):
    staff_user = getattr(request.user, "staffcoordinator_profile", None)
    if not staff_user:
        messages.error(request, "Staff user not found.")
        return redirect("staff_login")

    rental_property = get_object_or_404(RentalProperty, id=pk)

    if request.method == "POST":
        form = StaffRentalPropertyForm(request.POST, request.FILES, instance=rental_property)
        if form.is_valid():
            rental_instance = form.save(commit=False)
            rental_instance.staff_coordinator = staff_user
            setattr(rental_instance, flag_name, True)   
            rental_instance.save()
            form.save_m2m()
            return redirect(redirect_url)
    else:
        form = StaffRentalPropertyForm(instance=rental_property)

    context = {
        "form": form,
        context_key: rental_property,
    }
    return render(request, template_name, context)

@login_required(login_url='staff_login')
def staff_rental_land_edit(request, pk):
    return _handle_staff_rental_edit(
        request,
        pk,
        flag_name="land_category",
        redirect_url="staff_allo_rental_land_property_list",
        template_name="staff/rental/manage/edit/rental_land_edit.html",
        context_key="rental_land"
    )


@login_required(login_url='staff_login')
def staff_rental_residential_building_edit(request, pk):
    return _handle_staff_rental_edit(
        request,
        pk,
        flag_name="residential_building",
        redirect_url="staff_allo_rental_residential_building_list",
        template_name="staff/rental/manage/edit/rental_residential_building_edit.html",
        context_key="rental_residential_building"
    )


@login_required(login_url='staff_login')
def staff_rental_commercial_building_edit(request, pk):
    return _handle_staff_rental_edit(
        request,
        pk,
        flag_name="commercial_building",
        redirect_url="staff_allo_rental_commercial_building_list",
        template_name="staff/rental/manage/edit/rental_commercial_building_edit.html",
        context_key="rental_commercial_building"
    )