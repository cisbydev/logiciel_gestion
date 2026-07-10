from django.contrib import admin
from .models import  Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name_product', 'quantity_product', 'price_product', 'description_product', 'date_product', 'image_product')
    search_fields = ('name_product', 'description_product')

