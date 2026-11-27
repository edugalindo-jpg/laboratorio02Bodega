import os

from playwright.sync_api import sync_playwright

BASE = r"C:\Users\User\Downloads\proj_store_app/proj"
OUT = os.path.join(BASE, "evidencias")
os.makedirs(OUT, exist_ok=True)

TREE = """proyecto/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── core/
│   ├── apps.py
│   ├── views.py
│   └── templates/
├── store/
│   ├── admin.py
│   ├── migrations/
│   ├── management/
│   ├── models.py
│   ├── serializers.py
│   ├── templates/
│   ├── urls.py
│   └── views.py
└── client/
    ├── .env.example
    ├── index.html
    ├── package.json
    └── src/
        ├── App.jsx
        ├── main.jsx
        ├── styles.css
        ├── components/
        ├── pages/
        └── services/
"""


def shot(page, name):
    path = os.path.join(OUT, name)
    page.screenshot(path=path, full_page=False)
    return path


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 768})
    page.set_default_timeout(30000)

    html_path = os.path.join(OUT, "_tree.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write("<!DOCTYPE html><html><head><style>body{font-family:Consolas,monospace;background:#fff;color:#111;padding:24px;white-space:pre;}</style></head><body>" + TREE + "</body></html>")
    page.goto("file://" + html_path)
    page.wait_for_timeout(800)
    shot(page, "01_estructura_proyecto.png")

    page.goto("http://127.0.0.1:8000/admin/login/")
    page.fill("input[name=username]", "admin")
    page.fill("input[name=password]", "admin12345")
    page.click("input[type=submit]")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(1500)

    page.goto("http://127.0.0.1:8000/admin/store/category/")
    page.wait_for_timeout(2500)
    shot(page, "02_admin_categorias.png")

    page.goto("http://127.0.0.1:8000/admin/store/product/")
    page.wait_for_timeout(3000)
    shot(page, "03_admin_productos.png")

    page.goto("http://127.0.0.1:8000/api/products/")
    page.wait_for_timeout(3000)
    shot(page, "04_api_products_json.png")

    page.goto("http://127.0.0.1:8000/api/categories/")
    page.wait_for_timeout(3000)
    shot(page, "05_api_categories_json.png")

    page.goto("http://localhost:5173/")
    page.wait_for_selector(".card", timeout=20000)
    page.wait_for_timeout(2000)
    shot(page, "06_catalogo_react.png")

    page.select_option("select", "1")
    page.wait_for_timeout(3000)
    shot(page, "07_catalogo_filtrado.png")

    page.goto("http://localhost:5173/products/new")
    page.wait_for_timeout(3000)
    shot(page, "08_formulario_alta.png")

    page.goto("http://localhost:5173/products/1/edit")
    page.wait_for_timeout(4000)
    shot(page, "09_edicion_producto.png")

    page.goto("http://localhost:5173/")
    page.wait_for_selector(".card", timeout=20000)
    page.wait_for_timeout(1500)
    before = os.path.join(OUT, "10_borrado_o_estado.png")
    page.screenshot(path=before)
    page.on("dialog", lambda dialog: dialog.accept())
    page.click('button:has-text("Delete")')
    page.wait_for_timeout(4000)
    after = os.path.join(OUT, "10_borrado_o_estado_tras_borrar.png")
    page.screenshot(path=after)

    def abort(route, request):
        route.abort()

    page.route("**/api/products/**", abort)
    page.goto("http://localhost:5173/")
    page.wait_for_timeout(4000)
    shot(page, "11_estado_carga_error.png")
    page.unroute("**/api/products/**")

    page.goto("http://127.0.0.1:8000/api/products/")
    page.wait_for_timeout(2000)
    shot(page, "12_network_una_peticion.png")

    browser.close()

print("SCREENSHOTS_DONE")
for f in sorted(os.listdir(OUT)):
    if f.endswith(".png") or f.endswith(".html"):
        p = os.path.join(OUT, f)
        print("FILE", f, os.path.getsize(p))
