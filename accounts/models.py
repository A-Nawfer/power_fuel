from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=200)
    fullname = models.CharField(max_length=150)
    email = models.EmailField(max_length=254)
    password = models.TextField()
    user_role = models.CharField(max_length=100)
    active_status = models.BooleanField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class ResetPasswordToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.RESTRICT, db_column='user_id')
    token = models.CharField(max_length=254)