from django.db import models

# Create your models here.
from django.db import models
from inventario.models import Producto  # ajusta el nombre si tu app se llama distinto

class Venta(models.Model):
    # Relación a un Producto; si se borra el producto, se borran sus ventas
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    # Cantidad vendida (solo enteros positivos)
    cantidad = models.PositiveIntegerField()
    # Fecha/hora se asigna automáticamente al crear la venta
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Venta de {self.cantidad} {self.producto.nombre} el {self.fecha}"

    def save(self, *args, **kwargs):
        """
        Cada vez que se crea una venta:
        - Verificamos si hay stock suficiente.
        - Si no hay stock, no se guarda la venta y tiramos un error.
        """
        if self.pk is None:  # Venta nueva
            ok = self.producto.vender(self.cantidad)
            if not ok:
                raise ValueError("Stock insuficiente para realizar la venta.")
        # 👇 este `super()` TIENE que estar dentro del método (con 8 espacios de indentación)
        super().save(*args, **kwargs)
