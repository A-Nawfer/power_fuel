from django.urls import path
from . import views

urlpatterns = [
    # SUPER ADMIN
    path('pf-admin/fuel-stocks-list', views.pf_fuel_stocks, name='pf_fuel_stocks_list'),
    # FUEL STATION
    path('fs-admin/fuel-stocks', views.fs_fuel_stocks, name='fs_fuel_stocks'),
    path('fs-admin/add-fuel-stock', views.add_fuel_stock, name='add_fuel_stock'),
    path('fs-admin/edit-fuel-stock/<int:id>', views.edit_fuel_stock, name='edit_fuel_stock'),
    path('fs-admin/delete-fuel-stock/<int:id>', views.delete_fuel_stock, name='delete_fuel_stock'),
]