from django.urls import path
from . import views


urlpatterns = [
    # CONSUMER
    path('', views.consumer_index, name='consumer_index'),
    path('login', views.consumer_login, name='consumer_login'),
    path('register', views.consumer_register, name='consumer_register'),
    path('home', views.consumer_home, name='consumer_home'),
    path('logout', views.consumer_logout, name='consumer_logout'),
    path('account', views.consumer_account, name='consumer_account'),
    path('forgot-password', views.consumer_forgot_password, name='consumer_forgot_password'),
    path('reset-password/<token>', views.consumer_reset_password, name='consumer_reset_password'),

    # SUPER ADMIN
    path('pf-admin', views.super_admin_index, name='super_admin_index'),
    path('pf-admin/dashboard', views.super_admin_dashboard, name='super_admin_dashboard'),
    path('pf-admin/logout', views.super_admin_logout, name='super_admin_logout'),
    path('pf-admin/account', views.super_admin_account, name='super_admin_account'),
    path('pf-admin/forgot-password', views.super_admin_forgot_password, name='super_admin_forgot_password'),
    path('pf-admin/reset-password/<token>', views.super_admin_reset_password, name='super_admin_reset_password'),

    # FUEL STATION
    path('fs-admin', views.fs_admin_index, name='fs_admin_index'),
    path('fs-admin/dashboard', views.fs_admin_dashboard, name='fs_admin_dashboard'),
    path('fs-admin/logout', views.fs_admin_logout, name='fs_admin_logout'),
    path('fs-admin/account', views.fs_admin_account, name='fs_admin_account'),
    path('fs-admin/forgot-password', views.fs_admin_forgot_password, name='fs_admin_forgot_password'),
    path('fs-admin/reset-password/<token>', views.fs_admin_reset_password, name='fs_admin_reset_password'),
]