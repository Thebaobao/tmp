from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    username = models.CharField(max_length=256)
    email = models.EmailField(blank=True, unique=True)
    money = models.IntegerField(default=0)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

class WithdrawLog(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, null=True)
    amount = models.IntegerField()
    created_time = models.DateTimeField(auto_now_add=True)
    last_modify_time = models.DateTimeField(auto_now=True)

class RechargeLog(models.Model):
    user = models.ForeignKey("User", on_delete=models.SET_NULL, null=True)
    amount = models.IntegerField()
    created_time = models.DateTimeField(auto_now_add=True)
