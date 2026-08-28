from django.shortcuts import render, redirect

from . import models
from .forms import ProductoForm


def lista_productos(request):
    """
    Vista de listado (Ejercicio 6).
    Recorre la lista definida en models.py (datos estáticos en memoria)
    y la envía al template para su renderizado.
    """
    contexto = {"productos": models.productos}
    return render(request, "store/lista_productos.html", contexto)


def crear_producto(request):
    """
    Vista de creación (Ejercicio 8).
    - GET: muestra el formulario vacío.
    - POST: valida los datos y, si son correctos, agrega el producto a la
      lista en memoria (models.productos) y redirige al listado.
    Nota: como no hay base de datos, el producto agregado solo vive
    mientras el proceso del servidor de desarrollo siga corriendo; se
    pierde si el servidor se reinicia.
    """
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            models.agregar_producto(
                nombre=form.cleaned_data["nombre"],
                precio=form.cleaned_data["precio"],
                cantidad=form.cleaned_data["cantidad"],
            )
            return redirect("store:lista_productos")
    else:
        form = ProductoForm()

    return render(request, "store/crear_producto.html", {"form": form})
