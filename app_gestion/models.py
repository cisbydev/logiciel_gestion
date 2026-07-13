from django.db import models


class Product(models.Model):
    name_product = models.CharField(max_length=100)
    quantity_product = models.IntegerField(default=1)
    purchase_price = models.IntegerField(default=0, verbose_name="Prix d'achat") # NOUVEAU CHAMP
    price_product = models.IntegerField(default=0, verbose_name="Prix de vente")
    description_product = models.TextField(max_length=130)
    date_product = models.DateTimeField(auto_now_add=True)
    image_product = models.ImageField(upload_to='images_product')
    
    def __str__(self):
        return self.name_product
    


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity_sold = models.IntegerField(default=1, verbose_name="Quantité vendue")
    total_price = models.IntegerField(editable=False) 
    margin = models.IntegerField(editable=False, default=0) # NOUVEAU CHAMP : Marge brute
    date_sale = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # On calcule le total de la vente
        self.total_price = self.product.price_product * self.quantity_sold
        
        # On calcule la marge : (Prix de vente - Prix d'achat) * quantité
        benefice_unitaire = self.product.price_product - self.product.purchase_price
        self.margin = benefice_unitaire * self.quantity_sold
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity_sold} x {self.product.name_product} - {self.total_price} f"   