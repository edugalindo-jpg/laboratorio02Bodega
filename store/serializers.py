from rest_framework import serializers

from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    """Serializer de la categoria del catalogo."""

    class Meta:
        model = Category
        fields = ["id", "name", "description"]


class ProductSerializer(serializers.ModelSerializer):
    """Serializer del producto con la categoria anidada para lectura y
    un campo `category_id` (write_only) para crear/editar desde el cliente."""

    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        write_only=True,
        source="category",
        queryset=Category.objects.all(),
    )

    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "stock", "image", "category", "category_id"]
        read_only_fields = ["id", "image"]

    def create(self, validated_data):
        category = validated_data.pop("category", None)
        if category is None and validated_data.get("category_id") is not None:
            category = validated_data.pop("category_id")
        product = Product.objects.create(category=category, **validated_data)
        return product

    def update(self, instance, validated_data):
        category = validated_data.pop("category", None)
        if category is None and validated_data.get("category_id") is not None:
            category = validated_data.pop("category_id")
        instance.category = category
        instance.save()
        return instance
