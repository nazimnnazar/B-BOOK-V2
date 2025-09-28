from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from django.shortcuts import redirect 
from .sell_property_form import PublicUserPropertyForm,PublicUserPropertyQuickEntryForm,PropertyImageFormSet,PropertyNearbyTownFormSet,PropertyNearbyBusStopFormSet,PropertyAmenitiesForm,PropertyMoreDetailsForm,OwnershipForm
from django.db import transaction

@login_required(login_url='public_user_login')
def pb_sell_property_select(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    return render(request, 'public_user_app/property/sell_property_select_area.html')


# ████████████████████████████████████████████████████████████████████████████████████████████████████████
# █████                                          Add Sell Property                                   █████
# ████████████████████████████████████████████████████████████████████████████████████████████████████████

@login_required(login_url='public_user_login')
def save_staff_property(request, property_type, redirect_url):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    if request.method == 'POST': 
        form = PublicUserPropertyForm(request.POST, request.FILES)
 
        image_formset = PropertyImageFormSet(request.POST, request.FILES, prefix="images")
        nearby_town_formset = PropertyNearbyTownFormSet(request.POST, request.FILES, prefix="nearby_town")
        nearby_bus_formset = PropertyNearbyBusStopFormSet(request.POST, request.FILES, prefix="nearby_bus")
 
        amenities_form = PropertyAmenitiesForm(request.POST)
        more_details_form = PropertyMoreDetailsForm(request.POST)
        ownership_form = OwnershipForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    # Save main property
                    property_instance = form.save(commit=False)
                    setattr(property_instance, property_type, True)
                    property_instance.public_user = public_user
                    property_instance.approvals = "VERIFICATION_PENDING"
                    property_instance.save()
                    form.save_m2m()

                    # Bind formsets to the saved property instance
                    image_formset.instance = property_instance
                    nearby_town_formset.instance = property_instance
                    nearby_bus_formset.instance = property_instance

                    # Validate all formsets and one-to-one forms
                    all_valid = all([
                        image_formset.is_valid(),
                        nearby_town_formset.is_valid(),
                        nearby_bus_formset.is_valid(),
                        amenities_form.is_valid(),
                        more_details_form.is_valid(),
                        ownership_form.is_valid(),
                    ])

                    if all_valid:
                        # Save formsets
                        image_formset.save()
                        nearby_town_formset.save()
                        nearby_bus_formset.save()

                        # Save one-to-one forms
                        for one2one_form in [amenities_form, more_details_form, ownership_form]:
                            instance = one2one_form.save(commit=False)
                            instance.property = property_instance
                            instance.save()
                            one2one_form.save_m2m()

                        messages.success(request, 'Property created successfully!')
                        return redirect(redirect_url)
                    else:
                        messages.error(request, 'Please correct the errors in the forms below.')

            except Exception as e:
                messages.error(request, f'Error creating property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors in the main property form.')
        
    else:
        # GET request: initialize empty forms
        form = PublicUserPropertyForm()
        image_formset = PropertyImageFormSet(prefix="images")
        nearby_town_formset = PropertyNearbyTownFormSet(prefix="nearby_town")
        nearby_bus_formset = PropertyNearbyBusStopFormSet(prefix="nearby_bus")
        amenities_form = PropertyAmenitiesForm()
        more_details_form = PropertyMoreDetailsForm()
        ownership_form = OwnershipForm()

    context = {
        'form': form,
        'image_formset': image_formset,
        'nearby_town_formset': nearby_town_formset,
        'nearby_bus_formset': nearby_bus_formset,
        'amenities_form': amenities_form,
        'more_details_form': more_details_form,
        'ownership_form': ownership_form,
        'property_type_key': property_type,   
    }

    return render(request, 'public_user_app/property/full_fields/sell_creeate_property.html', context)


# Specific property views
@login_required(login_url='public_user_login')
def pb_sell_land_property(request):
    return save_staff_property(
        request, property_type='land_category', redirect_url='pb_sell_land_property'
    )

@login_required(login_url='public_user_login')
def pb_sell_residential_building(request):
    return save_staff_property(
        request, property_type='residential_building', redirect_url='pb_sell_residential_building'
    )

@login_required(login_url='public_user_login')
def pb_sell_commercial_building(request):
    return save_staff_property(
        request, property_type='commercial_building', redirect_url='pb_sell_commercial_building'
    ) 


# ████████████████████████████████████████████████████████████████████████████████████████████████████████
# █████                                                Quick Entry                                   █████
# ████████████████████████████████████████████████████████████████████████████████████████████████████████
 
@login_required(login_url='public_user_login')
def pb_sell_property_quick_entry(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')

    if request.method == "POST":
        form = PublicUserPropertyQuickEntryForm(request.POST)
        formset = PropertyImageFormSet(request.POST, request.FILES, prefix="images")

        if form.is_valid() and formset.is_valid():
            property_instance = form.save(commit=False)
            property_instance.public_user = public_user
            property_instance.approvals = "VERIFICATION_PENDING"
            property_instance.save()
            form.save_m2m()

            # Save all uploaded images
            images = formset.save(commit=False)
            for img in images:
                img.property = property_instance
                img.save()

            messages.success(request, 'Property created successfully with images!')
            return redirect('pb_sell_property_quick_entry')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PublicUserPropertyQuickEntryForm()
        formset = PropertyImageFormSet(prefix="images")

    return render(request, 'public_user_app/property/sell_property_quick_entry.html', {
        "form": form,
        "formset": formset
    })