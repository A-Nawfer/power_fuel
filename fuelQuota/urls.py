from django.urls import path
from . import views

urlpatterns = [
    path('pf-admin/fuel-quota', views.fuel_quota_list, name='fuel_quota'),
    path('pf-admin/allocate-fuel-quota', views.allocate_fuel_quota, name='allocate_fuel_quota'),
    path('pf-admin/edit-fuel-quota/<int:id>', views.edit_fuel_quota, name='edit_fuel_quota'),
    path('pf-admin/delete-fuel-quota/<int:id>', views.delete_fuel_quota, name='delete_fuel_quota'),
]