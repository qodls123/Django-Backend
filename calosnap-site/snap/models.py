from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class DietLog(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    contents = models.TextField(null=True, blank=True)
    mealtime = models.DateTimeField(null=True)
    mealtime_type = models.CharField(max_length=50, null=True, blank=True)
    calories = models.IntegerField(default=0)
    memo = models.CharField(max_length=300, null=True, blank=True)
    picture1 = models.ImageField(null=True, blank=True)
    picture2 = models.ImageField(null=True, blank=True)

    class Meta:
        ordering = ('-id',)

class Item(models.Model):
    title = models.CharField(max_length=255, blank=False, null=False)
    content = models.TextField(blank=True, null=False)
    remote_ip = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=False)
    due_date = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class AuthUser(AbstractUser):
    picture = models.ImageField(null=True, blank=True)
