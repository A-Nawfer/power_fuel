from django.db import models
from accounts.models import User


class Consumer(models.Model):
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    nic_number = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=100)
    address = models.CharField(max_length=254)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class VehicleDetails(models.Model):
    consumer = models.ForeignKey(Consumer, on_delete=models.RESTRICT)
    vehicle_type = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=100)
    chassis_number = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=100)
    fuel_quota = models.IntegerField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
