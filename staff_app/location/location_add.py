from django.shortcuts import render, redirect, get_object_or_404
from Property.models import Country, State, District, Taluk, PanchayatOrMunicipalityOrCorporation
from Property.location.loaction_forms import CountryForm, StateForm, DistrictForm, TalukForm, PanchayatForm

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from user_auth.models import *
from administration.location.utils import get_location_counts

@login_required(login_url='staff_login')
def staff_country_list(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    countries = Country.objects.all()
    form = CountryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_country_list_add')
    context = {"countries": countries, "form": form}
    context.update(get_location_counts())  
    return render(request, 'staff/location/country/staff_country_list.html', context)

@login_required(login_url='staff_login')
def staff_country_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    country = get_object_or_404(Country, pk=pk)
    form = CountryForm(request.POST or None, instance=country)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_country_list_add')
    context = {"country": country, "form": form}
    return render(request, 'staff/location/country/staff_country_edit.html', context)    

@login_required(login_url='staff_login')
def staff_country_delete(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    country = get_object_or_404(Country, pk=pk)
    country.delete()
    return redirect('staff_country_list_add')

# ==============STATE===========
@login_required(login_url='staff_login')
def staff_state_list(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    states = State.objects.all()
    form = StateForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_state_list_add')
    context = {"states": states, "form": form}
    context.update(get_location_counts())  
    return render(request, 'staff/location/state/staff_state_list.html', context)

@login_required(login_url='staff_login')
def staff_state_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    state = get_object_or_404(State, pk=pk)
    form = StateForm(request.POST or None, instance=state)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_state_list_add')
    context = {"state": state, "form": form}
    return render(request, 'staff/location/state/staff_state_edit.html', context)

@login_required(login_url='staff_login')
def staff_state_delete(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    state = get_object_or_404(State, pk=pk)
    state.delete()
    return redirect('staff_state_list_add')

# ==============DISTRICT===========
@login_required(login_url='staff_login')
def staff_district_list(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')  
    districts = District.objects.all()
    form = DistrictForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_district_list_add')
    context = {"districts": districts, "form": form}
    context.update(get_location_counts())  
    return render(request, 'staff/location/district/staff_district_list.html', context)

@login_required(login_url='staff_login')
def staff_district_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    district = get_object_or_404(District, pk=pk)
    form = DistrictForm(request.POST or None, instance=district)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_district_list_add')
    context = {"district": district, "form": form}
    return render(request, 'staff/location/district/staff_district_edit.html', context)

@login_required(login_url='staff_login')
def staff_district_delete(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    district = get_object_or_404(District, pk=pk)
    district.delete()
    return redirect('staff_district_list_add')


# ==============TALUK===========
@login_required(login_url='staff_login')
def staff_taluk_list(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')  
    taluk = Taluk.objects.all()
    form = TalukForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_taluk_list_add')
    context = {"taluk": taluk, "form": form}
    context.update(get_location_counts())  
    return render(request, 'staff/location/taluk/staff_taluk_list.html', context)

@login_required(login_url='staff_login')
def staff_taluk_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    taluk = get_object_or_404(Taluk, pk=pk)
    form = TalukForm(request.POST or None, instance=taluk)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_taluk_list_add')
    context = {"taluk": taluk, "form": form}
    return render(request, 'staff/location/taluk/staff_taluk_edit.html', context)
@login_required(login_url='staff_login')
def staff_taluk_delete(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    taluk = get_object_or_404(Taluk, pk=pk)
    taluk.delete()
    return redirect('staff_taluk_list_add')


# ==============PANCHAYAT===========
@login_required(login_url='staff_login')
def staff_panchayat_list(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')  
    panchayat = PanchayatOrMunicipalityOrCorporation.objects.all()
    form = PanchayatForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_panchayat_list_add')
    context = {"panchayat": panchayat, "form": form}
    context.update(get_location_counts())  
    return render(request, 'staff/location/panchayat/staff_panchayat_list.html', context)

@login_required(login_url='staff_login')
def staff_panchayat_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    panchayat = get_object_or_404(PanchayatOrMunicipalityOrCorporation, pk=pk)
    form = PanchayatForm(request.POST or None, instance=panchayat)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('staff_panchayat_list_add')
    context = {"panchayat": panchayat, "form": form}
    return render(request, 'staff/location/panchayat/staff_panchayat_edit.html', context)

@login_required(login_url='staff_login')
def staff_panchayat_delete(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    panchayat = get_object_or_404(PanchayatOrMunicipalityOrCorporation, pk=pk)
    panchayat.delete()
    return redirect('staff_panchayat_list_add')