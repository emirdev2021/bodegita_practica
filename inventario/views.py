from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
from .models import Producto

# Vista simple que muestra todos los productos
def lista_productos(request):
    productos = Producto.objects.all()  # traemos todos los productos de la BD
    return render(request, "inventario/lista_productos.html", {"productos": productos}) # pasamos los productos al template
#un template es un archivo html que se encuentra en la carpeta templates