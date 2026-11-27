"""Management command to seed the catalog with categories and products."""

import os

from django.conf import settings
from django.core.management.base import BaseCommand

from PIL import Image, ImageDraw, ImageFont

from store.models import Category, Product


class Command(BaseCommand):
    help = "Crea 3 categorias y 8 productos con imagenes locales (idempotente)."

    def _image_path(self, name):
        folder = os.path.join(str(settings.MEDIA_ROOT), "products")
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, f"{name}.png")

    def _create_image(self, name, color, label):
        path = self._image_path(name)
        image = Image.new("RGB", (400, 300), color)
        draw = ImageDraw.Draw(image)
        try:
            font = ImageFont.truetype("arial.ttf", 28)
        except Exception:
            font = ImageFont.load_default()
        draw.text((20, 120), label, fill=(255, 255, 255), font=font)
        image.save(path)
        return path

    def handle(self, *args, **options):
        electronics, _ = Category.objects.get_or_create(
            name="Electronics",
            defaults={"description": "Electronic devices and gadgets"},
        )
        home, _ = Category.objects.get_or_create(
            name="Home",
            defaults={"description": "Home appliances and decor"},
        )
        grocery, _ = Category.objects.get_or_create(
            name="Grocery",
            defaults={"description": "Food and beverages"},
        )

        catalog = [
            ("Auriculares Bluetooth", "Wireless headphones", 45.90, 12, electronics),
            ("Smartwatch", "Smart watch", 89.90, 8, electronics),
            ("Bateria externa", "Power bank", 25.50, 20, electronics),
            ("Luminaria LED", "LED lamp", 19.90, 30, home),
            ("Organizador de cables", "Cable organizer", 12.90, 40, home),
            ("Robot aspirador", "Vacuum robot", 149.90, 5, home),
            ("Cafe de especialidad", "Specialty coffee", 18.50, 50, grocery),
            ("Chocolate", "Dark chocolate", 7.90, 60, grocery),
        ]

        created = 0
        for name, description, price, stock, category in catalog:
            product, was_created = Product.objects.get_or_create(
                name=name,
                category=category,
                defaults={
                    "description": description,
                    "price": price,
                    "stock": stock,
                    "image": self._create_image(name, (30, 144, 255), name),
                },
            )
            if was_created:
                created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed completado. Categorias: {Category.objects.count()}, Productos creados: {created}"
            )
        )
