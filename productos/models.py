from django.db import models

# Create your models here.
class Productos(models.Model):
    nombre = models.CharField(max_length=100)
    fabricante = models.CharField(max_length=100)
    fecha_adq = models.DateField()

    def __str__(self):
        return f"{self.nombre} {self.fabricante} {self.fecha_adq}"
