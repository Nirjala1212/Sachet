from django.urls import path
from . import views

app_name = 'nearby'

urlpatterns = [

    path(
        '',
        views.nearby_services,
        name='nearby_services'
    ),

    path(
        'search/',
        views.search_services,
        name='search_services'
    ),

]