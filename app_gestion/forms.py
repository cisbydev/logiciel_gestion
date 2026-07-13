from django.forms import ModelForm
from .models import Product, Sale


    
class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['name_product', 'quantity_product', 'purchase_price', 'price_product', 'description_product', 'image_product']

class SaleForm(ModelForm):
    class Meta:
        model = Sale
        fields = ['product', 'quantity_sold']