from django.urls import path
from . import views


urlpatterns = [
    # CONSUMER
    path('stations-list', views.stations_list, name='stations_list'),

    # SUPER ADMIN
    path('consumers-list', views.consumers_list, name='consumers_list')
]