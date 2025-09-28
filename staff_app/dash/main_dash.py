from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.shortcuts import redirect
from django.contrib import messages
# Create your views here.
@login_required(login_url='staff_login')
def staff_dashboard(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
        
    # Get comprehensive dashboard statistics
    dashboard_stats = get_dashboard_statistics() 
    
    # Get property counts by category
    property_counts = get_property_counts() 
    
    context = {
        'staff_user': staff_user,
        'dashboard_stats': dashboard_stats, 
        'property_counts': property_counts, 
        'user_permissions': get_staff_permissions(staff_user),
    }
    
    return render(request, 'staff/dash/dashboard.html', context)

def get_dashboard_statistics():
    """Get overall dashboard statistics"""
    from Property.models import Property, RentalProperty
    return {
        'total_properties': Property.objects.count(),
        'total_rentals': RentalProperty.objects.count(),
        'total_staff': StaffCoordinator.objects.count(),
        'active_listings': Property.objects.filter(is_active=True).count() if hasattr(Property, 'is_active') else 0,
    }
 

def get_property_counts():
    """Get property counts by category"""
    from Property.models import Property, RentalProperty
    return {
        "residential_count": Property.objects.filter(residential_building=True).count(),
        "land_count": Property.objects.filter(land_category=True).count(),  
        "commercial_count": Property.objects.filter(commercial_building=True).count(),
        "rental_count": RentalProperty.objects.filter(land_category=True).count(),
        "residential_rental_count": RentalProperty.objects.filter(residential_building=True).count(),
        "commercial_rental_count": RentalProperty.objects.filter(commercial_building=True).count(),
    }
 
def get_staff_permissions(staff_user):
    """Get permissions and capabilities for the staff member"""
    return {
        'can_add_property': True,
        'can_edit_property': True,
        'can_delete_property': False,
        'can_manage_clients': True,
        'can_view_reports': True,
    }