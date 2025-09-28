from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from Property.models import Property
from Property.rental_models import RentalProperty
from public_user_app.rentals.rental_property_form import PublicUserRentalPropertyForm
from django.core.paginator import Paginator
from django.db.models import QuerySet
from public_user_app.entries_list.sell_propperty_view import get_public_user_property_counts


def get_paginated_rental_properties(request, public_user, filter_kwargs, choice_field, template, active_tab):
    counts = get_public_user_property_counts(public_user)

    # ✅ Cache choices only once
    APPROVAL_CHOICES = dict(RentalProperty._meta.get_field("approvals").choices)
    TYPE_CHOICES = dict(RentalProperty._meta.get_field(choice_field).choices)
    # ✅ Select only minimal required fields
    qs = (
        RentalProperty.objects.filter(public_user=public_user, **filter_kwargs)
        .values("id", "approvals", "rent_amount", choice_field, "created_at")  
        .order_by("-created_at")
    )
    # ✅ Use list comprehension (faster than loop+append)
    data_list = [
        {
            **obj,
            "approvals_display": APPROVAL_CHOICES.get(obj["approvals"], obj["approvals"]),
            f"{choice_field}_display": TYPE_CHOICES.get(obj[choice_field], obj[choice_field]),
        }
        for obj in qs
    ]
    # ✅ Pagination (5 per page)
    paginator = Paginator(data_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        **counts,
        "active_tab": active_tab,
        "page_obj": page_obj,
    }
    return render(request, template, context)

# ---------------- Land View ---------------- #
@login_required(login_url='public_user_login')
def pb_rental_property_land_view(request):
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login")
    return get_paginated_rental_properties(
        request, 
        public_user = public_user, 
        filter_kwargs={"land_category": True}, 
        choice_field="land_category_type", 
        template="public_user_app/entries_list/rental/rental_property_land_view.html", 
        active_tab="land"
    )  

@login_required(login_url='public_user_login')
def pb_rental_property_residential_building_view(request):
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login")
    return get_paginated_rental_properties(
        request, 
        public_user, 
        filter_kwargs={"residential_building": True}, 
        choice_field="residential_building_type", 
        template="public_user_app/entries_list/rental/rental_property_residential_building_view.html", 
        active_tab="residential"
    )

@login_required(login_url='public_user_login')
def pb_rental_property_commercial_building_view(request):
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login")
    return get_paginated_rental_properties(
        request, 
        public_user, 
        filter_kwargs={"commercial_building": True}, 
        choice_field="commercial_building_type", 
        template="public_user_app/entries_list/rental/rental_property_commercial_building_view.html", 
        active_tab="commercial"
    )