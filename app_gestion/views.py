from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Sale
from .forms import ProductForm, SaleForm
from django.contrib import messages 
from django.db.models import Sum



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


# edit product
def edit_product(request, id_product):
    product = get_object_or_404(Product, id=id_product)
    if request.method == "POST":
        # Il faut ajouter request.FILES ici pour gérer l'upload de la nouvelle image
        form = ProductForm(request.POST, request.FILES, instance=product)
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



def make_sale(request):
    if request.method == "POST":
        form = SaleForm(request.POST)
        if form.is_valid():
            # commit=False permet de créer l'objet sans le sauvegarder tout de suite en base
            sale = form.save(commit=False)
            product = sale.product
            
            # 1. On vérifie que le stock est suffisant
            if product.quantity_product >= sale.quantity_sold:
                # 2. On déduit le stock
                product.quantity_product -= sale.quantity_sold
                product.save() # On met à jour le produit
                
                # 3. On enregistre la vente
                sale.save()
                # On redirige vers la page du reçu en passant l'ID de la vente
                return redirect('receipt_view', id_sale=sale.id)
            else:
                # S'il n'y a pas assez de stock, on renvoie une erreur
                form.add_error('quantity_sold', 'Stock insuffisant pour réaliser cette vente.')
    else:
        form = SaleForm()
        
    return render(request, "make_sale.html", {"form": form})


def receipt_view(request, id_sale):
    # On récupère la vente spécifique
    sale = get_object_or_404(Sale, id=id_sale)
    return render(request, "receipt.html", {"sale": sale})



def dashboard_view(request):
    # 1. Calcul du chiffre d'affaires total (la somme de toutes les ventes)
    # S'il n'y a aucune vente, ça renvoie None, donc on utilise 'or 0' pour avoir 0
    total_revenue = Sale.objects.aggregate(total=Sum('total_price'))['total'] or 0

    # 2. Trouver le produit le plus vendu
    # On groupe par produit, on additionne les quantités vendues, et on trie par ordre décroissant
    top_product_data = Sale.objects.values('product__name_product').annotate(
        total_sold=Sum('quantity_sold')
    ).order_by('-total_sold').first()

    # 3. Récupérer les articles en rupture de stock imminente (ex: moins de 5 en stock)
    low_stock_products = Product.objects.filter(quantity_product__lt=5)

    context = {
        'total_revenue': total_revenue,
        'top_product_data': top_product_data,
        'low_stock_products': low_stock_products,
    }
    
    return render(request, "dashboard.html", context)