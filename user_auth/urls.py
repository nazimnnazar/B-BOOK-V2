from django.urls import path
from user_auth.forms_user.adminstration_view import *
from user_auth.forms_user.staff_views import *
from user_auth.public_user.public_user_views import *


urlpatterns = [
    path('admin-login',admin_login,name='admin_login'),
    path('admin-register',admin_register,name='admin-register'), 
    path('admin-logout',admin_logout,name='admin-logout'),

    # ==========STAFF==========
    path('staff/login/', staff_login, name='staff_login'),
    path('staff/register/', staff_register, name='staff_register'),
    path('staff/logout/', staff_logout, name='staff_logout'), 

    # PUBLIC-USER================
    path('public-user/login/', public_user_login, name='public_user_login'),
    path('public-user/register/', public_user_register, name='public_user_register'),
    path('public-user/logout/', public_user_logout, name='public_user_logout'),
    path('public-user/terms-and-conditions/', public_user_terms_and_conditions, name='public_user_terms_and_conditions'),
    
]