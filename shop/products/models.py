from django.db import models

# Create your models here.
class Stock(models.Model):
    quantity = models.IntegerField(default=0)
    def __str__(self):
        return f"Stock: {self.quantity} units"
    

class Product(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    short_description = models.CharField(max_length=200, null=True, blank=True)
    product_description = models.TextField()
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    
