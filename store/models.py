"""
Modelo de datos de la app 'store'.

La app expone la API REST del catalogo con los modelos Category y Product
(ver store/serializers.py y store/views.py). Ademas mantiene los datos de
demostracion de la semana 12 en una lista en memoria para las vistas que
usan render de templates.
"""

from django.db import models


class Category(models.Model):
    """Categoria del catalogo (1:N con Product)."""

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """Producto del catalogo (N:1 con Category)."""

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")

    def __str__(self):
        return self.name


# Datos de demostracion (semana 12): registros en memoria, no en base de datos.
productos = [
    {"id": 1, "nombre": "Arroz extra 1kg", "precio": 4.50, "cantidad": 30},
    {"id": 2, "nombre": "Aceite vegetal 1L", "precio": 8.90, "cantidad": 15},
    {"id": 3, "nombre": "Leche evaporada 400g", "precio": 3.20, "cantidad": 40},
    {"id": 4, "nombre": "Fideos spaghetti 500g", "precio": 2.80, "cantidad": 25},
    {"id": 5, "nombre": "Detergente en polvo 900g", "precio": 6.50, "cantidad": 12},
]


def siguiente_id():
    """Calcula el proximo id disponible a partir de la lista en memoria."""
    if not productos:
        return 1
    return max(p["id"] for p in productos) + 1


def agregar_producto(nombre, precio, cantidad):
    """Agrega un nuevo producto a la lista en memoria y lo devuelve."""
    nuevo = {
        "id": siguiente_id(),
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
    }
    productos.append(nuevo)
    return nuevo
