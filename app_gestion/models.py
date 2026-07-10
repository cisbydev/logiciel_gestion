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
    