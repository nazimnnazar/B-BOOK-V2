from django.shortcuts import render, redirect, get_object_or_404
from Property.models import Country, State, District, Taluk, PanchayatOrMunicipalityOrCorporation
from Property.location.loaction_forms import CountryForm, StateForm, DistrictForm, TalukForm, PanchayatForm
from .utils import get_location_counts
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from user_auth.models import *

# ---------------- COUNTRY ----------------
@login_required(login_url='admin_login')
def country_list(request):
    countries = Country.objects.all() 
 
    form = CountryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("location_add")
    context = {"countries": countries, "form": form}
    context.update(get_location_counts())    
    return render(request, "location/country_list.html", context)
@login_required(login_url='admin_login')
def country_edit(request, pk):
    country = get_object_or_404(Country, pk=pk)
    form = CountryForm(request.POST or None, instance=country)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("location_add")
    return render(request, "location/edit/edit_form.html", {"form": form, "title": "Edit Country"})
@login_required(login_url='admin_login')
def country_delete(request, pk):
    country = get_object_or_404(Country, pk=pk)
    country.delete()
    return redirect("location_add")

# ---------------- STATE ----------------
@login_required(login_url='admin_login')
def state_list(request):
    states = State.objects.select_related("country").all()
    state_count = states.count()
    form = StateForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("state_add")
    context = {"states": states, "form": form}
    context.update(get_location_counts())   # ✅ add counts
    return render(request, "location/state_list.html", context)
@login_required(login_url='admin_login')
def state_edit(request, pk):
    state = get_object_or_404(State, pk=pk)
    form = StateForm(request.POST or None, instance=state)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("state_add")
    return render(request, "location/edit/edit_form.html", {"form": form, "title": "Edit State"})
@login_required(login_url='admin_login')
def state_delete(request, pk):
    state = get_object_or_404(State, pk=pk)
    state.delete()
    return redirect("state_add")

# ---------------- DISTRICT ----------------
@login_required(login_url='admin_login')
def district_list(request):
    districts = District.objects.select_related("state").all() 
    form = DistrictForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("district_add")
    context = {"districts": districts, "form": form}
    context.update(get_location_counts())
    return render(request, "location/district_list.html", context)

@login_required(login_url='admin_login')
def district_edit(request, pk):
    district = get_object_or_404(District, pk=pk)
    form = DistrictForm(request.POST or None, instance=district)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("district_add")
    return render(request, "location/edit/edit_form.html", {"form": form, "title": "Edit District"})
@login_required(login_url='admin_login')
def district_delete(request, pk):
    district = get_object_or_404(District, pk=pk)
    district.delete()
    return redirect("district_add")

# ---------------- TALUK ----------------
@login_required(login_url='admin_login')

def taluk_list(request):
    taluks = Taluk.objects.select_related("district").all() 
    form = TalukForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("taluk_add")
    context = {"taluks": taluks, "form": form}
    context.update(get_location_counts())
    return render(request, "location/taluk_list.html", context)

def taluk_edit(request, pk):
    taluk = get_object_or_404(Taluk, pk=pk)
    form = TalukForm(request.POST or None, instance=taluk)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("taluk_add")
    return render(request, "location/edit/edit_form.html", {"form": form, "title": "Edit Taluk"})

def taluk_delete(request, pk):
    taluk = get_object_or_404(Taluk, pk=pk)
    taluk.delete()
    return redirect("taluk_add")

# ---------------- PANCHAYAT ----------------
def panchayat_list(request):
    panchayats = PanchayatOrMunicipalityOrCorporation.objects.select_related("taluk").all()
    form = PanchayatForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("panchayat_add")
    context = {"panchayats": panchayats, "form": form}
    context.update(get_location_counts())
    return render(request, "location/panchayat_list.html", context)

def panchayat_edit(request, pk):
    panchayat = get_object_or_404(PanchayatOrMunicipalityOrCorporation, pk=pk)
    form = PanchayatForm(request.POST or None, instance=panchayat)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("panchayat_add")
    return render(request, "location/edit/edit_form.html", {"form": form, "title": "Edit Panchayat"})

def panchayat_delete(request, pk):
    panchayat = get_object_or_404(PanchayatOrMunicipalityOrCorporation, pk=pk)
    panchayat.delete()
    return redirect("panchayat_add")
