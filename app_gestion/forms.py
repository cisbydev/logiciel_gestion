from django.forms import ModelForm
from .models import Product


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['name_product', 'quantity_product', 'price_product', 'description_product', 'image_product']