from django.shortcuts import render,get_object_or_404
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.shortcuts import redirect
from django.contrib import messages
from staff_app.buyer.forms import StaffBuyerEnquiryForm
from Buyer.models import BuyerEnquiry

def get_staff_rental_enquiry_property(staff_user):
    allocated_enquiry = BuyerEnquiry.objects.filter(
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    ).count()
    enquiry_count = BuyerEnquiry.objects.filter(
        staff_coordinator=staff_user
    ).count()
    return{
        "allocated_enquiry": allocated_enquiry,
        "enquiry_count": enquiry_count,
    }

@login_required(login_url='staff_login')
def staff_buyer_management_entry_list_coordinator(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    context = get_staff_rental_enquiry_property(staff_user)
    messages.info(request, 'Buyer management entry list loaded successfully.')
    return render(request, 'staff/buyer/staff_buyer_management_entry_list_coordinator.html', context)

@login_required(login_url='staff_login')
def add_buyer_enquiry(request):
    staff_user = get_object_or_404(StaffCoordinator, user=request.user)

    if request.method == 'POST':
        form = StaffBuyerEnquiryForm(request.POST)
        if form.is_valid():
            try:
                buyer_enquiry = form.save(commit=False)
                buyer_enquiry.staff_coordinator = staff_user

                # Ensure booleans follow property_type_choice
                choice = form.cleaned_data.get('property_type_choice')
                buyer_enquiry.land_category = (choice == 'land')
                buyer_enquiry.residential_building = (choice == 'residential')
                buyer_enquiry.commercial_building = (choice == 'commercial')

                buyer_enquiry.save()
                form.save_m2m()
                messages.success(request, 'Buyer enquiry created successfully!')
                return redirect('staff_create_buyer_enquiry')
            except Exception as e:
                logger.error("Error creating buyer enquiry: %s", str(e), exc_info=True)
                messages.error(request, f'Error creating buyer enquiry: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StaffBuyerEnquiryForm(initial={'staff_coordinator': staff_user})
        messages.info(request, 'Please fill out the buyer enquiry form.')

    return render(request, 'staff/buyer/add_buyer_enquiry.html', {
        'form': form,
        'staff_user': staff_user,
        'page_title': 'Add Buyer Enquiry',
    })



@login_required(login_url='staff_login')
def allocated_all_buyer_enquiry(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    allocated_enquiry = BuyerEnquiry.objects.filter(
        panchayat_or_municipality_or_corporation__in=staff_user.permitted_panchayats.all()
    )
    return render(request, 'staff/buyer/allocated_all_buyer_enquiry.html', {'allocated_enquiry': allocated_enquiry})

@login_required(login_url='staff_login')
def my_entriess(request):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    entries = BuyerEnquiry.objects.filter(staff_coordinator=staff_user)
    return render(request, 'staff/buyer/my_entriess.html', {'entries': entries})

@login_required(login_url='staff_login')
def buyer_enquiry_view(request, pk):    
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    buyer_enquiry = BuyerEnquiry.objects.get(id=pk)
    return render(request, 'staff/buyer/buyer_enquiry_view.html', {'buyer_enquiry': buyer_enquiry})

@login_required(login_url='staff_login')
def buyer_enquiry_edit(request, pk):
    try:
        staff_user = StaffCoordinator.objects.get(user=request.user)
    except StaffCoordinator.DoesNotExist:
        messages.error(request, 'Staff user not found.')
        return redirect('staff_login')
    return render(request, 'staff/buyer/buyer_enquiry_edit.html')