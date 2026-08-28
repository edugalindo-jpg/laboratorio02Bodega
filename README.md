# Tienda de Barrio — Control de Productos (App `store`)

## Problemática

En muchas tiendas pequeñas, el control de productos se realiza manualmente,
lo que puede generar confusiones al saber qué productos están disponibles.
Esta aplicación permite registrar y visualizar los productos de la tienda
de manera sencilla. Está pensada para el encargado o dueño de la tienda,
que necesita mantener un listado actualizado de sus productos.

## Requisitos funcionales

- RF01: El sistema debe permitir registrar un nuevo producto.
- RF02: El sistema debe permitir visualizar el listado de productos disponibles.
- RF03: El sistema debe permitir ingresar el nombre del producto.
- RF04: El sistema debe permitir ingresar el precio del producto.
- RF05: El sistema debe permitir ingresar la cantidad disponible del producto.
- RF06: El sistema debe validar que los datos ingresados en el formulario sean correctos.

## App creada

Se creó la app `store` dentro del proyecto `config`, registrada en
`INSTALLED_APPS` junto a `core`. No usa base de datos ni migraciones:
los productos se definen como una lista de diccionarios en `store/models.py`
y las vistas leen y agregan datos directamente sobre esa lista en memoria.

> Importante: como no hay base de datos, los productos agregados desde el
> formulario se pierden cada vez que se reinicia el servidor de desarrollo.
> Esto es un comportamiento esperado para este laboratorio.

## Rutas

| Ruta            | Vista              | Descripción                          |
|-----------------|--------------------|---------------------------------------|
| `/store/`       | `lista_productos`  | Listado de productos (RF02)          |
| `/store/nuevo/` | `crear_producto`   | Formulario de alta de producto (RF01, RF03-RF06) |

## Cómo ejecutar

```bash
python -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Luego abrir `http://127.0.0.1:8000/store/` en el navegador.

## Estructura relevante

```
config/          # Project (settings, urls raíz)
core/            # App base con templates/base.html
store/           # Nueva app del laboratorio
  models.py      # Lista de productos en memoria
  forms.py       # ProductoForm (forms.Form)
  views.py       # lista_productos, crear_producto
  urls.py        # rutas de la app
  templates/store/
    lista_productos.html
    crear_producto.html
```
