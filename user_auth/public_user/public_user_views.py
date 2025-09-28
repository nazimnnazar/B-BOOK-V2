from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages 
from user_auth.models import PublicUser  
from user_auth.public_user.public_user_form import *

def public_user_login(request):
    if request.method == 'POST':
        form = PublicUserLoginForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            public_user = PublicUser.objects.get(phone=phone)
            user = public_user.user  

            login(request, user)
            messages.success(request, "Welcome back!")
            return redirect('pb_user_dashboard')
    else:
        form = PublicUserLoginForm()

    return render(request, 'user_auth/public_user/public_user_login.html', {'form': form})


from django.db import IntegrityError

def public_user_register(request):
    if request.method == "POST":
        form = PublicUserRegisterForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Registration successful! You can now log in.")
                return redirect("public_user_login")
            except IntegrityError:
                # Defensive: map DB uniqueness error to phone field
                form.add_error('phone', "This account already exists with this mobile number.")
    else:
        form = PublicUserRegisterForm()
    return render(request, 'user_auth/public_user/public_user_register.html', {'form': form})


def public_user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('public_user_login')


def public_user_terms_and_conditions(request):
    return render(request, 'user_auth/public_user/public_user_terms_and_conditions.html')


