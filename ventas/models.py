from django.db import models

# Create your models here.
from django.db import models
from inventario.models import Producto  # ajusta el nombre si tu app se llama distinto

# Modelo para representar las ventas
class Venta(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Venta de {self.cantidad} {self.producto.nombre} el {self.fecha}"

    def save(self, *args, **kwargs):
        """
        Sobrescribimos save() para que cada vez que se cree una venta
        automáticamente descuente stock del producto.
        """
        if self.pk is None:  # pk=None significa que es una venta nueva (no una actualización)
            self.producto.vender(self.cantidad) 
        super().save(*args, **kwargs) #super sirve para llamar al método original

#el codigo de arriba es para que cada vez que se cree una venta
#automáticamente descuente stock del producto.