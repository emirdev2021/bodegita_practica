from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Producto

# Esto habilita el modelo Producto en el panel de administración
admin.site.register(Producto)
