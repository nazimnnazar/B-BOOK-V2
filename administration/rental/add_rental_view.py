from django.shortcuts import render, redirect
from django.contrib import messages 
from .forms import RentalPropertyForm
from django.contrib.auth.decorators import login_required
from user_auth.models import *


@login_required(login_url='admin_login')
def select_rental_property(request):
    return render(request, 'rental/select_rental_property.html')

@login_required(login_url='admin_login')
def create_rental_land(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            rental_instance = form.save(commit=False)   
            rental_instance.land_category = True
            rental_instance.administration = administer_user  
            rental_instance.save()
            form.save_m2m()  
            messages.success(request, "Rental property created successfully!")
            return redirect('create_rental_land')   
    else:
        form = RentalPropertyForm()

    return render(request, 'rental/create_rental_land.html', {'form': form})

@login_required(login_url='admin_login')
def create_rental_residential_building(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            rental_instance = form.save(commit=False)   
            rental_instance.residential_building = True
            rental_instance.administration = administer_user  
            rental_instance.save()
            form.save_m2m()  
            messages.success(request, "Rental property created successfully!")
            return redirect('create_rental_residential_building')   
    else:
        form = RentalPropertyForm()

    return render(request, 'rental/create_rental_residential_building.html', {'form': form})

@login_required(login_url='admin_login')
def create_rental_commercial_building(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    if request.method == 'POST':
        form = RentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            rental_instance = form.save(commit=False)   
            rental_instance.commercial_building = True
            rental_instance.administration = administer_user  
            rental_instance.save()
            form.save_m2m()  
            messages.success(request, "Rental property created successfully!")
            return redirect('create_rental_commercial_building')   
    else:
        form = RentalPropertyForm()

    return render(request, 'rental/create_rental_commercial_building.html', {'form': form})