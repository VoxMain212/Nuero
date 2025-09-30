from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=False, related_name='profile')
    is_staff_member = models.BooleanField(default=False, help_text='Является ли сотрудником')

    def __str__(self):
        return self.user.email
    

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name    

class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    content = models.TextField()

    def __str__(self):
        return f'{self.name} - {self.email}' 
    

class FAQS(models.Model):
    query = models.CharField(max_length=250)
    answer = models.TextField()

    def __str__(self):
        return self.query
    

class BaseComponent(models.Model):
    title = models.CharField('Название', max_length=150)
    price = models.DecimalField('Цена', max_digits=100, decimal_places=2)

    class Meta:
        abstract = True

    def __str__(self):
        return f'{self.title}'


class Motherboard(BaseComponent):
    socket = models.CharField(max_length=40, blank=True)      # LGA1700, AM5
    form_factor = models.CharField(max_length=20, blank=True) # ATX, mATX, ITX
    ram_type = models.CharField(max_length=10, blank=True)    # DDR4 / DDR5


class CPU(BaseComponent):
    socket = models.CharField(max_length=40, blank=True)      # Должен совпадать с материнкой
    cores = models.PositiveSmallIntegerField(blank=True, null=True)

class GPU(BaseComponent):
    vram_gb = models.PositiveSmallIntegerField(blank=True, null=True)
    length_mm = models.PositiveSmallIntegerField(blank=True, null=True)  


class RAM(BaseComponent):
    type = models.CharField(max_length=20, blank=True)        # DDR4 / DDR5
    capacity_gb = models.PositiveSmallIntegerField(blank=True, null=True)

class PSU(BaseComponent):
    wattage = models.PositiveSmallIntegerField(blank=True, null=True)

class Case(BaseComponent):
    form_factor = models.CharField(max_length=30, blank=True)  # ATX, mATX, ITX
    max_gpu_length_mm = models.PositiveSmallIntegerField(blank=True, null=True)

class Build(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='builds')
    name = models.CharField(max_length=200, default="Моя сборка")
    motherboard = models.ForeignKey(Motherboard, on_delete=models.SET_NULL, null=True)
    cpu = models.ForeignKey(CPU, on_delete=models.SET_NULL, null=True)
    gpu = models.ForeignKey(GPU, on_delete=models.SET_NULL, null=True)
    ram = models.ForeignKey(RAM, on_delete=models.SET_NULL, null=True)
    psu = models.ForeignKey(PSU, on_delete=models.SET_NULL, null=True)
    case = models.ForeignKey(Case, on_delete=models.SET_NULL, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.user.user.username}"
