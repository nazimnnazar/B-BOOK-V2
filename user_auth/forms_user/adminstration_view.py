from django.shortcuts import render,redirect
from user_auth.forms_user.adminstration_forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def admin_login(request):
    if request.method == 'POST':
        form = AdminLoginForm(request, data=request.POST)  
        if form.is_valid():
            username_or_phone = form.cleaned_data['username']
            password = form.cleaned_data['password'] 
            try:
                admin_profile = Administration.objects.get(phone=username_or_phone)
                username = admin_profile.user.username
            except Administration.DoesNotExist:
                username = username_or_phone   

            # Authenticate normally
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Welcome back!")
                return redirect('admin_dashboard')
            else:
                form.add_error(None, 'Invalid username or password.')
    else:
        form = AdminLoginForm(request)

    return render(request, 'user_auth/administration/admin_login.html', {'form': form})


def admin_register(request):
    if request.method == "POST":
        form = AdministrationRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Administration account created successfully.")
            return redirect("admin_login")
    else:
        form = AdministrationRegisterForm()
    return render(request, "user_auth/administration/admin_register.html", {"form": form})


def admin_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("admin_login")
