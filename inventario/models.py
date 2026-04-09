from django.db import models
from django.shortcuts import *

# Create your models here.

class productos(models.Model):
    codigo = models.IntegerField(primary_key=True)
    cantidad = models.IntegerField(default=0)
    detalle = models.CharField(max_length=200)
    costo = models.FloatField()
    venta = models.FloatField()