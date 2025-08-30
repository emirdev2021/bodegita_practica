from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_productos, name="lista_productos"),
    path("aumentar/<int:producto_id>/", views.aumentar_stock, name="aumentar_stock"),
    path("vender/<int:producto_id>/", views.vender_producto, name="vender_producto"),
]
