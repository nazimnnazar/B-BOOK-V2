from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from django.shortcuts import redirect
from Property.rental_models import RentalProperty
from .rental_property_form import PublicUserRentalPropertyForm

@login_required(login_url='public_user_login')
def pb_create_rental_property_land(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login') 

    if request.method == 'POST':
        form = PublicUserRentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            try:
                property_instance = form.save(commit=False)
                property_instance.public_user = public_user
                property_instance.land_category = True
                property_instance.approvals = "VERIFICATION_PENDING"
                property_instance.save()
                form.save_m2m()
                messages.success(request, 'Rental property created successfully!')
                return redirect('pb_create_rental_property_land')
            except Exception as e:
                messages.error(request, f'Error creating rental property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PublicUserRentalPropertyForm()
    context = {
        'title': 'Rental Land Property Create',
        'form': form,
    }
    return render(request, 'public_user_app/rentals/rental_property_create.html', context)

@login_required(login_url='public_user_login')
def pb_create_rental_property_residential_building(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login') 

    if request.method == 'POST':
        form = PublicUserRentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            try:
                property_instance = form.save(commit=False)
                property_instance.public_user = public_user
                property_instance.residential_building = True
                property_instance.approvals = "VERIFICATION_PENDING"
                property_instance.save()
                form.save_m2m()
                messages.success(request, 'Rental property created successfully!')
                return redirect('pb_create_rental_property_residential_building')
            except Exception as e:
                messages.error(request, f'Error creating rental property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PublicUserRentalPropertyForm()

    context = {
        'title': 'Residential Building Property Create', 
        'form': form,
    }
    return render(request, 'public_user_app/rentals/rental_property_create.html',context)

@login_required(login_url='public_user_login')
def pb_create_rental_property_commercial_building(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login') 

    if request.method == 'POST':
        form = PublicUserRentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            try:
                property_instance = form.save(commit=False)
                property_instance.public_user = public_user
                property_instance.commercial_building = True
                property_instance.approvals = "VERIFICATION_PENDING"
                property_instance.save()
                form.save_m2m()
                messages.success(request, 'Rental property created successfully!')
                return redirect('pb_create_rental_property_residential_building')
            except Exception as e:
                messages.error(request, f'Error creating rental property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PublicUserRentalPropertyForm()

    context = { 
        'form': form,
        'title': 'Commercial Building Property Create',
    }
    return render(request, 'public_user_app/rentals/rental_property_create.html',context)