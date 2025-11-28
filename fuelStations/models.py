from django.db import models
from accounts.models import User

# Create your models here.
class FuelStation(models.Model):
    user = models.ForeignKey(User, on_delete=models.RESTRICT)
    branch_code = models.CharField(max_length=100)
    branch_name = models.CharField(max_length=200)
    location = models.CharField(max_length=254)
    manager = models.CharField(max_length=200)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)