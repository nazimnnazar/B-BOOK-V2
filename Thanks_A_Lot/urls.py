from django.contrib import admin
from django.urls import path,include 
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('administration/',include('administration.urls')),
    path('buyer/',include('Buyer.urls')), 
    path('select2/', include('django_select2.urls')),
    path('user-auth/',include('user_auth.urls')),
    path('staff/',include('staff_app.urls')),
    path('public-user/',include('public_user_app.urls')),
    path('public-app/',include('public_app.urls'))
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
