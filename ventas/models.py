from django.db import models

# Create your models here.

class ventas(models.Model):
    meta = models.DateTimeField(auto_now_add=True)
    nombre = models.CharField(default='NUeva venta', max_length=200)
    monto = models.FloatField(default=0)
