from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from user_auth.models import *
from Property.models import *
from Buyer.models import *
from user_auth.activitylog_models import ActivityLog

@login_required(login_url='admin_login')
def admin_dashboard(request): 
    user_count = User.objects.count() 
    sell_property_count = Property.objects.count()
    rental_property_count = RentalProperty.objects.count()
    enquiry_count = BuyerEnquiry.objects.count()
    recent_activities = ActivityLog.objects.filter(user=request.user).order_by("-timestamp")[:10]

    context = {
        'user_count': user_count, 
        'sell_property_count': sell_property_count,
        'rental_property_count': rental_property_count,
        'enquiry_count': enquiry_count,
        'activities': recent_activities
    }
    return render(request, 'dashboard/admin_dashboard.html', context)