# Laboratorio 13 - Estructura de una aplicación de comercio electrónico

## 1. Descripción breve del proyecto y reparto servidor/cliente

Este laboratorio convierte la aplicación de la tienda del semestre anterior en una
**API REST** con Django + Django REST Framework, y un **cliente web** en React + Vite que
consume dicha API.

- **Backend (servidor):** Django expone la API REST del catálogo en `/api/`. Los datos se
  persisten con base de datos (SQLite en desarrollo) mediante los modelos `Category` y
  `Product`.
- **Frontend (cliente):** React en la carpeta `client/` consume la API **únicamente** a
  través de la capa de servicios (`client/src/services/`). Ningún componente escribe URLs ni
  llama a Axios directamente.

## 2. Estructura de carpetas

```text
proyecto/
├── manage.py
├── requirements.txt
├── config/            # Configuracion del proyecto Django (settings, urls, asgi, wsgi)
├── core/              # App base: templates/base.html, home
├── store/             # App del catalogo
│   ├── admin.py
│   ├── migrations/
│   ├── management/commands/seed_catalog.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   ├── views.py
│   └── templates/
└── client/            # Cliente React (Vite)
    ├── .env.example
    ├── index.html
    ├── package.json
    └── src/
        ├── App.jsx
        ├── main.jsx
        ├── services/
        │   ├── apiClient.js
        │   ├── categoryService.js
        │   └── productService.js
        ├── pages/
        │   ├── CatalogPage/
        │   └── ProductFormPage/
        └── components/
            ├── CategoryFilter/
            ├── ErrorMessage/
            ├── Loading/
            └── ProductCard/
```

## 3. Como levantarlo en Windows (paso a paso)

### Backend (puerto 8000)

```bash
cd C:\ruta\del\proyecto
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py seed_catalog
python manage.py createsuperuser
python manage.py runserver
```

- `python manage.py seed_catalog` crea 3 categorias y 8 productos con imagenes locales.
- `python manage.py createsuperuser` crea el superusuario de desarrollo.
- La API queda en `http://127.0.0.1:8000/api/`.

### Frontend (puerto 5173)

```bash
cd client
npm install
copy .env.example .env
npm run dev
```

- El cliente consume `VITE_API_URL` (por defecto `http://127.0.0.1:8000/api`).
- Catalogo: `http://localhost:5173/`
- Alta de producto: `http://localhost:5173/products/new`
- Edicion de producto: `http://localhost:5173/products/:id/edit`

## 4. Tabla de la API

| Metodo | Ruta | Descripcion | Ejemplo de respuesta |
|---|---|---|---|
| GET | `/api/categories/` | Lista categorias | `[{"id":1,"name":"Electronics","description":"..."}]` |
| GET | `/api/categories/{id}/` | Detalle categoria | `{"id":1,"name":"Electronics","description":"..."}` |
| POST | `/api/categories/` | Crear categoria | `201 Created` |
| PUT | `/api/categories/{id}/` | Modificar categoria | `200 OK` |
| DELETE | `/api/categories/{id}/` | Eliminar categoria | `204 No Content` |
| GET | `/api/products/` | Lista productos (filtro `?category=<id>`) | `[{"id":1,"name":"...","category":{"id":1,"name":"...","description":"..."}}]` |
| GET | `/api/products/{id}/` | Detalle producto | `{"id":1,"name":"...","category":{"id":1,"name":"...","description":"..."}}` |
| POST | `/api/products/` | Crear producto | `201 Created` |
| PUT | `/api/products/{id}/` | Modificar producto | `200 OK` |
| DELETE | `/api/products/{id}/` | Eliminar producto | `204 No Content` |

## 5. Diagrama del catalogo

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : "1:N"
    CATEGORY {
        int id PK
        string name
        string description
    }
    PRODUCT {
        int id PK
        string name
        string description
        decimal price
        int stock
        string image
        int category_id FK
    }
```

## 6. Observaciones

- Se decidió anidar la categoria dentro del producto (`category` como serializer anidado)
  para que el listado de productos traiga la categoria en **una sola peticion**, evitando un
  segundo `GET /api/products/{id}/` solo por el nombre de la categoria.
- Se decidió centralizar el consumo de la API en una **capa de servicios** (`apiClient.js`,
  `productService.js`, `categoryService.js`), de modo que ningun componente importe Axios ni
  escriba URLs.

## 7. Reparto del trabajo del equipo

| Integrante | Tarea |
|---|---|
| Edu Galindo | Backend (API REST) y cliente (React) |

## 8. Commit y push

```bash
git add -A
git commit -m "Laboratorio 13: API REST del catalogo con serializadores anidados y CRUD completo"
git push origin main
```
