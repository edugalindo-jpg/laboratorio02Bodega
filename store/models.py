"""
Modelo de datos de la app 'store'.

Esta aplicación NO usa base de datos ni migraciones (requisito del laboratorio).
Los "registros" viven en memoria, como una lista de diccionarios, y se
pierden cada vez que se reinicia el servidor de desarrollo. Esto es
intencional: el objetivo es practicar el flujo MVT y el manejo de Forms,
no la persistencia con Django ORM.
"""

# Entidad principal: Producto
# Campos definidos según los requisitos capturados en el Ejercicio 2
# (RF01-RF06): nombre, precio y cantidad disponible.
productos = [
    {"id": 1, "nombre": "Arroz extra 1kg", "precio": 4.50, "cantidad": 30},
    {"id": 2, "nombre": "Aceite vegetal 1L", "precio": 8.90, "cantidad": 15},
    {"id": 3, "nombre": "Leche evaporada 400g", "precio": 3.20, "cantidad": 40},
    {"id": 4, "nombre": "Fideos spaghetti 500g", "precio": 2.80, "cantidad": 25},
    {"id": 5, "nombre": "Detergente en polvo 900g", "precio": 6.50, "cantidad": 12},
]


def siguiente_id():
    """Calcula el próximo id disponible a partir de la lista en memoria."""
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
