from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages 
from Property.models import Property
from Property.rental_models import RentalProperty
from public_user_app.property.sell_property_form import PublicUserPropertyForm
from django.core.paginator import Paginator
from django.db.models import QuerySet

def get_public_user_property_counts(public_user):
    return {
        'land_count': Property.objects.filter(land_category=True, public_user=public_user).count(),
        'residential_building_count': Property.objects.filter(residential_building=True, public_user=public_user).count(),
        'commercial_building_count': Property.objects.filter(commercial_building=True, public_user=public_user).count(),
        'rental_land_count': RentalProperty.objects.filter(land_category=True, public_user=public_user).count(),
        'rental_residential_count': RentalProperty.objects.filter(residential_building=True, public_user=public_user).count(),
        'rental_commercial_count': RentalProperty.objects.filter(commercial_building=True, public_user=public_user).count(),
    }
# ==================Property List==================
# ✅ Helper function to avoid repeating the same code for land, residential, and commercial properties
def get_paginated_properties(request, public_user, filter_kwargs, choice_field, template, active_tab):
    """
    Generic helper for paginated property views.
    - request: Django request object
    - public_user: logged-in public user profile
    - filter_kwargs: dict used to filter the queryset (e.g., {"land_category": True})
    - choice_field: field name for type (e.g., "land_category_type")
    - template: template to render
    - active_tab: string for active UI tab
    """ 
    # ✅ Get counts of user properties (custom function from your project)
    counts = get_public_user_property_counts(public_user)
    # ✅ Choice mappings for approvals and the property type (land, residential, commercial)
    APPROVAL_CHOICES = dict(Property._meta.get_field("approvals").choices)
    TYPE_CHOICES = dict(Property._meta.get_field(choice_field).choices)
    # ✅ Query database but fetch only required fields (keeps queries light & optimized)
    qs = (
        Property.objects.filter(public_user=public_user, **filter_kwargs)  # Filter by type + current user
        .values("id", "approvals", "property_total_price", choice_field, "created_at")  # Only needed fields
        .order_by("-created_at")  # Newest first
    )
    # ✅ Replace raw codes with human-readable labels using choice mappings
    data_list = []
    for obj in qs:
        # Translate approval status (e.g., "VERIFICATION_PENDING" → "Verification Pending")
        obj["approvals_display"] = APPROVAL_CHOICES.get(obj["approvals"], obj["approvals"])
        # Translate category/building type (e.g., "AGR" → "Agricultural Land")
        obj[f"{choice_field}_display"] = TYPE_CHOICES.get(obj[choice_field], obj[choice_field])
        data_list.append(obj)

    # ✅ Paginate results (5 per page)
    paginator = Paginator(data_list, 5)
    page_number = request.GET.get("page")  # Current page number from query params
    page_obj = paginator.get_page(page_number)  # Safe page retrieval (returns empty page if invalid)
    # ✅ Build final context for the template
    context = {
        **counts,           # Merge property counts
        "active_tab": active_tab,  # Active tab for UI highlighting
        "page_obj": page_obj,      # Paginated property data
    }
    # ✅ Render template with context
    return render(request, template, context)
    
# ---------------- Land View ---------------- #
@login_required(login_url="public_user_login")  # Require login, redirect to login page if not logged in
def sell_propperty_land_view(request):
    # ✅ Get logged-in public user profile
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")  # Show error message if no profile
        return redirect("public_user_login")        
    return get_paginated_properties(
        request=request,
        public_user=public_user,
        filter_kwargs={"land_category": True},  # Only land properties
        choice_field="land_category_type",      # Choices for land type
        template="public_user_app/entries_list/sell_propperty_land_view.html",  # Template
        active_tab="land",  # For UI active tab
    )  
# ---------------- Residential Building View ---------------- #
@login_required(login_url="public_user_login")
def sell_propperty_residential_building_view(request):
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login")

    return get_paginated_properties(
        request=request,
        public_user=public_user,
        filter_kwargs={"residential_building": True},  # Only residential properties
        choice_field="residential_building_type",      # Choices for residential type
        template="public_user_app/entries_list/sell_propperty_residential_building_view.html",
        active_tab="residential",
    )


# ---------------- Commercial Building View ---------------- #
@login_required(login_url="public_user_login")
def sell_propperty_commercial_building_view(request):
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login")

    return get_paginated_properties(
        request=request,
        public_user=public_user,
        filter_kwargs={"commercial_building": True},  # Only commercial properties
        choice_field="commercial_building_type",      # Choices for commercial type
        template="public_user_app/entries_list/sell_propperty_commercial_building_view.html",
        active_tab="commercial",
    )


# ==============PROPERTY-VIEW=============  
@login_required(login_url='public_user_login')
def sell_propperty_details(request, pk, prop_type, template, context_name):
    """
    Generic property details view including related objects.
    """
    public_user = getattr(request.user, "public_profile", None)
    if not public_user:
        messages.error(request, "Public user not found.")
        return redirect("public_user_login") 

    property_obj = get_object_or_404(
        Property,
        pk=pk,
        public_user=public_user,
        **{prop_type: True}
    )

    # Fetch related objects
    images = property_obj.general_images.all()           
    nearby_towns = property_obj.nearby_towns.all()          
    nearby_bus_stops = property_obj.nearby_bus_stops.all()   
    amenities = getattr(property_obj, "within_amenities", None)   
    more_details = getattr(property_obj, "property_more_details", None) 
    ownership = getattr(property_obj, "ownership", None)   


# inside sell_propperty_details
    property_type = None
    if property_obj.land_category:
        property_type = "land_category"
    elif property_obj.residential_building:
        property_type = "residential_building"
    elif property_obj.commercial_building:
        property_type = "commercial_building"
    context = {
        context_name: property_obj,
        "property": property_obj,  
        "property_type": property_type,
        "images": images,
        "nearby_towns": nearby_towns,
        "nearby_bus_stops": nearby_bus_stops,
        "amenities": amenities,
        "more_details": more_details,
        "ownership": ownership,
    }

    return render(request, template, context)

# ---------------- Land ---------------- #
@login_required(login_url='public_user_login')
def sell_propperty_land_details(request, pk):
    return sell_propperty_details(
        request,
        pk,
        prop_type="land_category",
        template="public_user_app/entries_list/details/sell_propperty_land_details.html",
        context_name="land",
    ) 
# ---------------- Residential ---------------- #
@login_required(login_url='public_user_login')
def sell_propperty_residential_building_details(request, pk):
    return sell_propperty_details(
        request,
        pk,
        prop_type="residential_building",
        template="public_user_app/entries_list/details/sell_propperty_land_details.html",
        context_name="residential_building",
    ) 
# ---------------- Commercial ---------------- #
@login_required(login_url='public_user_login')
def sell_propperty_commercial_building_details(request, pk):
    return sell_propperty_details(
        request,
        pk,
        prop_type="commercial_building",
        template="public_user_app/entries_list/details/sell_propperty_land_details.html",
        context_name="commercial_building",
    )


# ==============PROPERTY-Edit=============
@login_required(login_url='public_user_login')
def sell_propperty_land_edit(request, pk):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    land = get_object_or_404(Property, pk=pk) 
    if request.method == 'POST':
        form = PublicUserPropertyForm(request.POST, request.FILES, instance=land)
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.public_user = public_user
            property_instance.land_category = True  
            property_instance.save()
            form.save_m2m()
            messages.success(request, 'Property has been successfully Edited.')
            return redirect(request.path)
    else:
        form = PublicUserPropertyForm(instance=land)
    context = {'form': form, 'land': land}
    return render(request, 'public_user_app/entries_list/edit/sell_propperty_land_edit.html', context)
@login_required(login_url='public_user_login')
def sell_propperty_residential_building_edit(request, pk): 
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    residential_building = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = PublicUserPropertyForm(request.POST, request.FILES, instance=residential_building)
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.public_user = public_user
            property_instance.residential_building = True  
            property_instance.save()
            form.save_m2m()
            messages.success(request, 'Property has been successfully Edited.')
            return redirect(request.path)
    else:
        form = PublicUserPropertyForm(instance=residential_building)
    context = {'form': form, 'residential_building': residential_building,}
    return render(request, 'public_user_app/entries_list/edit/sell_propperty_residential_building_edit.html', context)
@login_required(login_url='public_user_login')
def sell_propperty_commercial_building_edit(request, pk):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    commercial_building = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = PublicUserPropertyForm(request.POST, request.FILES, instance=commercial_building)
        if form.is_valid():
            property_instance = form.save(commit=False)
            property_instance.public_user = public_user
            property_instance.commercial_building = True  
            property_instance.save()
            form.save_m2m()
            messages.success(request, 'Property has been successfully Edited.')
            return redirect(request.path)
    else:
        form = PublicUserPropertyForm(instance=commercial_building)
    context = {'form': form, 'commercial_building': commercial_building,}
    return render(request, 'public_user_app/entries_list/edit/sell_propperty_commercial_building_edit.html', context)
 
 