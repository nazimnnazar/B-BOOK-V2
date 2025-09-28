from django.shortcuts import render
from django.contrib import messages
from django.shortcuts import redirect
from .register_forms import StaffRegistrationForm
from user_auth.models import *
def staff_control_dash(request):
    return render(request, 'staff_control/staff_control_dash.html')

def register_staff(request):
    if request.method == 'POST':
        form = StaffRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member registered successfully!')
            return redirect('register_staff')
    else:
        form = StaffRegistrationForm()
    return render(request, 'staff_control/register_list/register_staff.html', {'form': form})

def staff_list(request):
    staff_list = StaffCoordinator.objects.all()
    return render(request, 'staff_control/register_list/staff_list.html', {'staff_list': staff_list})
 