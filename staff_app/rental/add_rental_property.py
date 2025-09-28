from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import StaffRentalPropertyForm
from user_auth.models import StaffCoordinator

# ======= HELPER: GET STAFF USER =======
def get_staff_user(request):
    try:
        return StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return None
 
# ======= GENERIC ADD RENTAL PROPERTY =======
@login_required(login_url='staff_login')
def add_staff_rental_property(request, property_type):
    staff_user = get_staff_user(request)
    if not staff_user:
        return redirect('staff_login')

    if request.method == 'POST':
        form = StaffRentalPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            rental_instance = form.save(commit=False)
            rental_instance.staff_coordinator = staff_user

            # Set the property type
            if property_type == 'land':
                rental_instance.land_category = True
            elif property_type == 'residential':
                rental_instance.residential_building = True
            elif property_type == 'commercial':
                rental_instance.commercial_building = True
            rental_instance.save()
            form.save_m2m()
            messages.success(request, "Rental property created successfully!")
            # Redirect to the appropriate page
            redirect_map = {
                'land': 'staff_create_rental_land_property',
                'residential': 'staff_create_rental_residential_building',
                'commercial': 'staff_create_rental_commercial_building'
            }
            return redirect(redirect_map.get(property_type, 'staff_select_rental_property'))

    else:
        form = StaffRentalPropertyForm()

    # Map template per property type
    template_map = {
        'land': 'staff/rental/add_rental_land_property.html',
        'residential': 'staff/rental/add_rental_residential_building.html',
        'commercial': 'staff/rental/add_rental_commercial_building.html'
    }
    return render(request, template_map.get(property_type, 'staff/rental/select_rental_property.html'), {'form': form})

# ======= OPTIONAL SHORTCUT VIEWS =======
@login_required(login_url='staff_login')
def add_staff_rental_land_property(request):
    return add_staff_rental_property(request, 'land')

@login_required(login_url='staff_login')
def add_staff_rental_residential_building(request):
    return add_staff_rental_property(request, 'residential')

@login_required(login_url='staff_login')
def add_staff_rental_commercial_building(request):
    return add_staff_rental_property(request, 'commercial')
