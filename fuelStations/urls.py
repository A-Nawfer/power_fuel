from django.urls import path
from . import views

urlpatterns = [
    path('pf-admin/fuel-stations', views.fuel_stations, name='fuel_stations'),
    path('pf-admin/add-fuel-station', views.add_fuel_station, name='add_fuel_station'),
    path('pf-admin/edit-fuel-station/<int:id>', views.edit_fuel_station, name='edit_fuel_station'),
    path('pf-admin/delete-fuel-station/<int:id>', views.delete_fuel_station, name='delete_fuel_station'),
]