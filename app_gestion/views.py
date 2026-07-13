from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Sale
from .forms import ProductForm, SaleForm
from django.contrib import messages 
from django.db.models import Sum
from django.utils import timezone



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



from django.utils import timezone
# ... (garde tes autres imports)

def dashboard_view(request):
    # --- 1. Statistiques Globales ---
    total_revenue = Sale.objects.aggregate(total=Sum('total_price'))['total'] or 0
    total_margin = Sale.objects.aggregate(total=Sum('margin'))['total'] or 0

    # --- 2. Statistiques du Jour ---
    today = timezone.now().date()
    sales_today = Sale.objects.filter(date_sale__date=today)
    
    revenue_today = sales_today.aggregate(total=Sum('total_price'))['total'] or 0
    margin_today = sales_today.aggregate(total=Sum('margin'))['total'] or 0

    # --- 3. Top Produit & Alertes ---
    top_product_data = Sale.objects.values('product__name_product').annotate(
        total_sold=Sum('quantity_sold')
    ).order_by('-total_sold').first()

    low_stock_products = Product.objects.filter(quantity_product__lt=5)

    # --- 4. Journal des 5 dernières ventes ---
    recent_sales = Sale.objects.all().order_by('-date_sale')[:5]

    context = {
        'total_revenue': total_revenue,
        'total_margin': total_margin,
        'revenue_today': revenue_today,
        'margin_today': margin_today,
        'top_product_data': top_product_data,
        'low_stock_products': low_stock_products,
        'recent_sales': recent_sales,
    }
    
    return render(request, "dashboard.html", context)