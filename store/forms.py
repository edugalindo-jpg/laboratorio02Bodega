from django import forms


class ProductoForm(forms.Form):
    """
    Formulario simple (forms.Form, no ModelForm) porque no existe un
    modelo de base de datos: los campos corresponden uno a uno con los
    requisitos funcionales capturados en el Ejercicio 2 (RF03, RF04, RF05).
    """

    nombre = forms.CharField(
        label="Nombre del producto",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    precio = forms.DecimalField(
        label="Precio (S/)",
        max_digits=8,
        decimal_places=2,
        min_value=0,
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "0.10"}),
    )
    cantidad = forms.IntegerField(
        label="Cantidad disponible",
        min_value=0,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )
