from django.db import models
from fuelStations.models import FuelStation
from consumers.models import Consumer

class fuelRequest(models.Model):
    request_token = models.CharField(max_length=250)
    fuel_station = models.ForeignKey(FuelStation, on_delete=models.RESTRICT)
    fuel_type = models.CharField(max_length=250)
    requesting_quota = models.IntegerField()
    status = models.CharField(max_length=250)
    time_slot = models.CharField(max_length=250, blank=True, null=True)
    request_user = models.ForeignKey(Consumer, on_delete=models.RESTRICT)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)