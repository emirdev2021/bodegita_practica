from django.db import models

# Create your models here.
from django.db import models

# Modelo para representar los productos de la distribuidora
class Producto(models.Model):
    nombre = models.CharField(max_length=100)  # nombre del producto (ej: Coca Cola 1.5L)
    precio = models.DecimalField(max_digits=10, decimal_places=2)  # precio con 2 decimales
    stock = models.IntegerField(default=0)  # cantidad disponible en stock
    descripcion = models.TextField(blank=True, null=True)  # descripción del producto
    def __str__(self):
        # Esto define cómo se muestra el producto en el admin y en queries
        return f"{self.nombre} - {self.stock} unidades"
    def vender(self, cantidad):
        """
        Este método descuenta 'cantidad' del stock actual.
        Si no hay suficiente stock, devuelve False.
        """
        if self.stock >= cantidad:
            self.stock -= cantidad
            self.save()  # guarda el cambio en la base de datos
            return True
        return False
