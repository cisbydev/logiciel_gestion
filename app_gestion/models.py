from django.db import models


class Product(models.Model):
    name_product = models.CharField(max_length=100)
    quantity_product = models.IntegerField(default=1)
    price_product = models.IntegerField(default=0)
    description_product = models.TextField(max_length=130)
    date_product = models.DateTimeField(auto_now_add=True)
    image_product = models.ImageField(upload_to='images_product')
    
    def __str__(self):
        return self.name_product
    


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity_sold = models.IntegerField(default=1, verbose_name="Quantité vendue")
    total_price = models.IntegerField(editable=False) # Calculé automatiquement
    date_sale = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Calcule le prix total avant de sauvegarder (prix du produit * quantité)
        self.total_price = self.product.price_product * self.quantity_sold
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity_sold} x {self.product.name_product} - {self.total_price} f"   
    