from django.contrib import admin
from django.urls import path, include
from accounts import views
from django.urls import path, include
urlpatterns = [
    path('', views.home, name='home'),

    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),

    path('contacts/', include('contacts.urls')),
    path('nearby/', include('nearby.urls')),
]