from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import PropertyForm
from Property.models import Property 
from user_auth.models import *
from django.contrib.auth.decorators import login_required
from administration.activity.log_activity import log_activity


@login_required(login_url='admin_login')
def select_property(request): 
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "select_property", request)  
    return render(request, 'property/create/select_property.html')

# =============CREATE-LAND============
@login_required(login_url='admin_login')
def create_land(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "create_land", request)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                property_instance = form.save(commit=False)
                property_instance.land_category = True
                property_instance.administration = administer_user
                property_instance.save()
                form.save_m2m()   
                messages.success(request, 'Property created successfully!')
                return redirect('create_land')   
            except Exception as e:
                messages.error(request, f'Error creating property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PropertyForm() 

    context = {
        'form': form,
        'title': 'Add New Property',
    }
    return render(request, 'property/create/create_property.html', context)

@login_required(login_url='admin_login')
def create_residential_building(request):
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "create_residential_building", request)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                property_instance = form.save(commit=False) 
                property_instance.residential_building = True
                property_instance.administration = administer_user
                property_instance.save()
                form.save_m2m()    
                messages.success(request, 'Property created successfully!')
                return redirect('create_residential_building')  
            except Exception as e:
                messages.error(request, f'Error creating property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PropertyForm()
    
    context = {
        'form': form,
        'title': 'Add New Property',
    }
    return render(request, 'property/create/residential_buildin.html',context )

@login_required(login_url='admin_login')
def create_commercial_building(request):   
    try:
        administer_user = Administration.objects.get(user=request.user)
    except Administration.DoesNotExist:
        messages.error(request, 'Administer user not found.')
        return redirect('admin_login')
    log_activity(request.user, "create_commercial_building", request)
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                property_instance = form.save(commit=False)
                property_instance.commercial_building = True
                property_instance.administration = administer_user
                property_instance.save()
                form.save_m2m()
                messages.success(request, 'Property created successfully!')
                return redirect('create_commercial_building')  
            except Exception as e:
                messages.error(request, f'Error creating property: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PropertyForm()
    
    context = {
        'form': form,
        'title': 'Add New Property',
    } 
    return render(request, 'property/create/commercial_buildin.html', context)
