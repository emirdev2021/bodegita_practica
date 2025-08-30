# inventario/views.py
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib import messages
from .models import Producto
from ventas.models import Venta

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, "inventario/lista_productos.html", {"productos": productos})

def aumentar_stock(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.stock += 1
    producto.save()
    messages.success(request, f"Se agregó stock a {producto.nombre}.")
    return redirect("lista_productos")

def vender_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    try:
        venta = Venta(producto=producto, cantidad=1)
        venta.save()
        messages.success(request, f"Venta registrada de {producto.nombre}.")
    except ValueError:
        messages.error(request, f"Stock insuficiente para {producto.nombre}.")
    return redirect("lista_productos")
