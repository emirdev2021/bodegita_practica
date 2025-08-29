from django.db import models

# Create your models here.
from django.db import models

# Modelo para representar los productos de la distribuidora
class Producto(models.Model):
    nombre = models.CharField(max_length=100)  # nombre del producto (ej: Coca Cola 1.5L)
    precio = models.DecimalField(max_digits=10, decimal_places=2)  # precio con 2 decimales
    stock = models.IntegerField(default=0)  # cantidad disponible en stock

    def __str__(self):
        # Esto define cómo se muestra el producto en el admin y en queries
        return f"{self.nombre} - {self.stock} unidades"
