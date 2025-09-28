from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from user_auth.models import StaffCoordinator
from staff_app.property.forms import *

 
def get_staff_user(request):
    return get_object_or_404(StaffCoordinator, user=request.user)

@login_required(login_url='staff_login')
def select_property(request):
    staff_user = get_staff_user(request)
    return render(request, 'staff/property/add/add_select_property.html') 


def get_staff_user(request):
    return get_object_or_404(StaffCoordinator, user=request.user)


# ████████████████████████████████████████████████████████████████████████████████████████████████████████
# █████                                          Add Sell Property                                   █████
# ████████████████████████████████████████████████████████████████████████████████████████████████████████

@login_required(login_url='staff_login')
def save_property(request, property_type, redirect_url): 
    staff_user = get_staff_user(request)

    if request.method == 'POST':
        form = StaffPropertyForm(request.POST, request.FILES)
        image_formset = PropertyImageFormSet(request.POST, request.FILES, prefix='image', instance=form.instance)
        nearby_town_formset = PropertyNearbyTownFormSet(request.POST, request.FILES, prefix='nearby_town', instance=form.instance)
        nearby_bus_formset = PropertyNearbyBusStopFormSet(request.POST, request.FILES, prefix='nearby_bus', instance=form.instance)

        amenities_form = PropertyAmenitiesForm(request.POST)
        more_details_form = PropertyMoreDetailsForm(request.POST)
        ownership_form = OwnershipForm(request.POST)

        all_valid = all([
            form.is_valid(),
            image_formset.is_valid(),
            nearby_town_formset.is_valid(),
            nearby_bus_formset.is_valid(),
            amenities_form.is_valid(),
            more_details_form.is_valid(),
            ownership_form.is_valid(),
        ])

        if all_valid:
            try:
                with transaction.atomic():
                    property_instance = form.save(commit=False)
                    setattr(property_instance, property_type, True)
                    property_instance.staff_coordinator = staff_user
                    property_instance.save()
                    form.save_m2m()

                    # Save formsets
                    for fs in [image_formset, nearby_town_formset, nearby_bus_formset]:
                        fs.instance = property_instance
                        fs.save()

                    # Save one-to-one forms if data entered
                    for one2one_form in [amenities_form, more_details_form, ownership_form]:
                        instance = one2one_form.save(commit=False)
                        instance.property = property_instance
                        if (hasattr(one2one_form, 'has_data') and one2one_form.has_data()) or \
                           (not hasattr(one2one_form, 'has_data') and any(one2one_form.cleaned_data.values())):
                            instance.save()
                            one2one_form.save_m2m()

                messages.success(request, 'Property created successfully!')
                return redirect(redirect_url)

            except Exception as e:
                messages.error(request, f'Error creating property: {e}')

        else:
            # Collect detailed errors for SweetAlert
            error_messages = []

            def collect_errors(f, prefix=""):
                for field, errors in f.errors.items():
                    for error in errors:
                        error_messages.append(f"{prefix}{field}: {error}")

            collect_errors(form)
            collect_errors(amenities_form, "Amenities - ")
            collect_errors(more_details_form, "More Details - ")
            collect_errors(ownership_form, "Ownership - ")

            for fs, name in [(image_formset, "Image"), (nearby_town_formset, "Nearby Town"), (nearby_bus_formset, "Nearby Bus")]:
                for i, f in enumerate(fs.forms):
                    collect_errors(f, f"{name} #{i+1} - ")

            messages.error(request, "<br>".join(error_messages))

    else:
        form = StaffPropertyForm()
        image_formset = PropertyImageFormSet(prefix='image')
        nearby_town_formset = PropertyNearbyTownFormSet(prefix='nearby_town')
        nearby_bus_formset = PropertyNearbyBusStopFormSet(prefix='nearby_bus')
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
        'title': 'Add New Property',
        'property_type': property_type.replace('_', ' ').title(),
    }

    return render(request, 'staff/property/add/add_sell_property.html', context)


@login_required(login_url='staff_login')
def add_land_property(request):
    return save_property(request, property_type='land_category', redirect_url='staff_create_land_property')


@login_required(login_url='staff_login')
def add_residential_building(request):
    return save_property(request, property_type='residential_building', redirect_url='staff_create_residential_building')


@login_required(login_url='staff_login')
def add_commercial_building(request):
    return save_property(request, property_type='commercial_building', redirect_url='staff_create_commercial_building')

# ████████████████████████████████████████████████████████████████████████████████████████████████████████
# █████                                         Edit Sell Property                                   █████
# ████████████████████████████████████████████████████████████████████████████████████████████████████████
@login_required(login_url='staff_login')
def sell_edit_property(request, pk, property_type=None, redirect_url=None):
    staff_user = get_staff_user(request)
    property_instance = get_object_or_404(Property, pk=pk, staff_coordinator=staff_user) 
    if not property_type:
        property_type = "land_category"  # default

    # Default redirect_url if not passed
    if not redirect_url:
        redirect_url = request.path  # reload same page

    if request.method == 'POST':
        form = StaffPropertyForm(request.POST, request.FILES, instance=property_instance)
        image_formset = PropertyImageFormSet(request.POST, request.FILES, prefix='image', instance=property_instance)
        nearby_town_formset = PropertyNearbyTownFormSet(request.POST, request.FILES, prefix='nearby_town', instance=property_instance)
        nearby_bus_formset = PropertyNearbyBusStopFormSet(request.POST, request.FILES, prefix='nearby_bus', instance=property_instance)

        amenities_form = PropertyAmenitiesForm(request.POST, instance=getattr(property_instance, "within_amenities", None))
        more_details_form = PropertyMoreDetailsForm(request.POST, instance=getattr(property_instance, "property_more_details", None))
        ownership_form = OwnershipForm(request.POST, instance=getattr(property_instance, "ownership", None) if hasattr(property_instance, "ownership") else None)

        all_valid = all([
            form.is_valid(),
            image_formset.is_valid(),
            nearby_town_formset.is_valid(),
            nearby_bus_formset.is_valid(),
            amenities_form.is_valid(),
            more_details_form.is_valid(),
            ownership_form.is_valid(),
        ])

        if all_valid:
            try:
                with transaction.atomic():
                    property_instance = form.save(commit=False)
                    setattr(property_instance, property_type, True)
                    property_instance.staff_coordinator = staff_user
                    property_instance.save()
                    form.save_m2m()

                    for fs in [image_formset, nearby_town_formset, nearby_bus_formset]:
                        fs.instance = property_instance
                        fs.save()

                    for one2one_form in [amenities_form, more_details_form, ownership_form]:
                        instance = one2one_form.save(commit=False)
                        instance.property = property_instance
                        instance.save()
                        one2one_form.save_m2m()

                messages.success(request, 'Property updated successfully!')
                return redirect(redirect_url)

            except Exception as e:
                messages.error(request, f'Error updating property: {e}')

    else:
        form = StaffPropertyForm(instance=property_instance)
        image_formset = PropertyImageFormSet(prefix='image', instance=property_instance)
        nearby_town_formset = PropertyNearbyTownFormSet(prefix='nearby_town', instance=property_instance)
        nearby_bus_formset = PropertyNearbyBusStopFormSet(prefix='nearby_bus', instance=property_instance)
        amenities_form = PropertyAmenitiesForm(instance=getattr(property_instance, "within_amenities", None))
        more_details_form = PropertyMoreDetailsForm(instance=getattr(property_instance, "property_more_details", None))
        ownership_form = OwnershipForm(instance=getattr(property_instance, "ownership", None) if hasattr(property_instance, "ownership") else None)

    context = {
        'form': form,
        'image_formset': image_formset,
        'nearby_town_formset': nearby_town_formset,
        'nearby_bus_formset': nearby_bus_formset,
        'amenities_form': amenities_form,
        'more_details_form': more_details_form,
        'ownership_form': ownership_form,
        'title': 'Edit Property',
        'property_type': property_type.replace('_', ' ').title(),
        'property_instance': property_instance,
        'property_type_key': property_type,   
    }

    return render(request, 'staff/property/add/edit_sell_property.html', context)


@login_required(login_url='staff_login')
def edit_land_property(request, pk):
    return sell_edit_property(request, pk, property_type='land_category', redirect_url=request.path)

@login_required(login_url='staff_login')
def edit_residential_building(request, pk):
    return sell_edit_property(request, pk, property_type='residential_building', redirect_url=request.path)

@login_required(login_url='staff_login')
def edit_commercial_building(request, pk):
    return sell_edit_property(request, pk, property_type='commercial_building', redirect_url=request.path)

 