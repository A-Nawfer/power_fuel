from django.db import models

# Create your models here.
class FuelQuota(models.Model):
    vehicle_type = models.CharField(max_length=250)
    fuel_type = models.CharField(max_length=250)
    quota = models.IntegerField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)