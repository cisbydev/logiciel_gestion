from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


def index_view(request):
    products = Product.objects.all()
    return render(request, "index_product.html", {"products": products})
