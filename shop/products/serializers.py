from rest_framework import serializers

from .models import Product, Stock

class StockSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stock
        fields = ['id', 'quantity']



class ProductSerializer(serializers.ModelSerializer):
    stock = StockSerializer()

    class Meta:
        model = Product
        fields = ['id', 'name', 'short_description', 'product_description', 'stock', 'price']

        