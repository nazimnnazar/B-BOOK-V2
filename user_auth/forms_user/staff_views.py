from django.shortcuts import render,redirect
from user_auth.forms_user.staff_forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def staff_login(request):
    if request.method == 'POST':
        form = StaffLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            try:
                staff_profile = StaffCoordinator.objects.get(phone=username)
                username = staff_profile.user.username
            except StaffCoordinator.DoesNotExist:
                username = username
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Welcome back!{{user.username}}")
                return redirect('staff_dashboard')
            else:
                form.add_error(None, 'Invalid username or password.')
    else:
        form = StaffLoginForm()
    return render(request, 'user_auth/staff/staff_login.html', {'form': form}) 

def staff_register(request):
    if request.method == "POST":
        form = StaffRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Staff registered successfully!")
            return redirect("staff_login")
    else:
        form = StaffRegisterForm()
    return render(request, 'user_auth/staff/staff_register.html', {'form': form})

def staff_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("staff_login")
