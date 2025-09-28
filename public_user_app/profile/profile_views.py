from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from django.shortcuts import redirect
from user_auth.public_user.public_user_form import PublicUserProfileForm
from functools import wraps

# ========================= Helper Decorator =========================
def get_public_user(func):
    """
    Decorator to fetch the logged-in public user profile.
    If not found, redirects to login page with an error message.
    """
    @wraps(func)
    def wrapper(request, *args, **kwargs):
        try:
            public_user = getattr(request.user, "public_profile", None)
            if not public_user:
                raise PublicUser.DoesNotExist
        except PublicUser.DoesNotExist:
            messages.error(request, "Public user not found.")
            return redirect('public_user_login')
        return func(request, public_user, *args, **kwargs)
    return wrapper

@login_required(login_url='public_user_login')
@get_public_user
def pb_user_profile(request,public_user):
 
        # =============Profile Complete =========
    public_user = request.user.public_profile
    completion_percentage = public_user.profile_completion()
    return render(request, 'public_user_app/profile/profile.html', {
        'completion_percentage': completion_percentage
    })

@login_required(login_url='public_user_login')
def pb_user_profile_settings(request,id):
    try:
        public_user = PublicUser.objects.get(id=id)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    if request.method == 'POST':
        form = PublicUserProfileForm(request.POST, request.FILES, instance=public_user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('pb_user_profile_settings',id=id)
    else:
        form = PublicUserProfileForm(instance=public_user)
    return render(request, 'public_user_app/profile/profile_settings.html', {'form': form})

@login_required(login_url='public_user_login')
@get_public_user
def pb_user_account_delete(request,public_user):
    return render(request, 'public_user_app/profile/account_delete.html')

@login_required(login_url='public_user_login')
@get_public_user
def pb_user_account_tems_and_conditions(request,public_user):
    return render(request, 'public_user_app/profile/tems_and_conditions.html')

@login_required(login_url='public_user_login')
@get_public_user
def pb_user_profile_activities(request,public_user):
    return render(request, 'public_user_app/profile/profile_activities.html')