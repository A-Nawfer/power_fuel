from django.urls import path
from . import views


urlpatterns = [
    # CONSUMER
    path('requests', views.fuel_requests, name='fuel_requests'),
    path('send-fuel-request', views.send_fuel_request, name='send_fuel_request'),
    # FUEL STATION
    path('fs-admin/fuel-requests', views.fs_fuel_requests, name='fs_requests'),
    path('fs-admin/fuel-request/<int:id>', views.fs_fuel_request, name='fs_request'),
]