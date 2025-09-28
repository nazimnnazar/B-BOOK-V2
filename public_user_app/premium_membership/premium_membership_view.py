from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user_auth.models import *
from django.contrib import messages
from django.shortcuts import redirect 

@login_required(login_url='public_user_login')

def pb_premium_membership(request):
    try:
        public_user = PublicUser.objects.get(user=request.user)
    except PublicUser.DoesNotExist:
        messages.error(request, 'Public user not found.')
        return redirect('public_user_login')
    return render(request, 'public_user_app/premium_membership/premium_membership.html')