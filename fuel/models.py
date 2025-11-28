from django.db import models
from fuelStations.models import FuelStation


class FuelStocks(models.Model):
    fuel_type = models.CharField(max_length=150)
    stock = models.IntegerField()
    fuel_station = models.ForeignKey(FuelStation, on_delete=models.RESTRICT)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
