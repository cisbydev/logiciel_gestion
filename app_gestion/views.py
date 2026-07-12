from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm



def index_view(request):
    products = Product.objects.all()
    return render(request, "index_product.html", {"products": products})


#add product
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("index_views")
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})


#edit product
def edit_product(request, id_product):
    product = Product.objects.get(id=id_product)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('index_views')
    else:
        form = ProductForm(instance=product)
        
    return render(request, 'edit_product.html', {'form': form})
        


#delete product
def delete_product(request, id_product):
    product = get_object_or_404(Product, id=id_product)
    product.delete()
    return redirect('index_views')