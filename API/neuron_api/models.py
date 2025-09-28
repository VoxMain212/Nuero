from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    is_staff_member = models.BooleanField(default=False, help_text='Является ли сотрудником')
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.email or self.username
    

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class Build(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='builds')
    name = models.CharField(max_length=200, default="Моя сборка")
    motherboard = models.CharField(max_length=200, blank=True)
    cpu = models.CharField(max_length=200, blank=True)
    gpu = models.CharField(max_length=200, blank=True)
    ram = models.CharField(max_length=200, blank=True)
    psu = models.CharField(max_length=200, blank=True)
    case = models.CharField(max_length=200, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.user.username}"
    

class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    content = models.TextField()

    def __str__(self):
        return f'{self.name} - {self.email}' 