from rest_framework import serializers
from .models import StockItem, StockPurchase, StockSale, WarehouseStock


class StockItemSerializer(serializers.ModelSerializer):
    available_stock = serializers.ReadOnlyField()
    total_stock = serializers.ReadOnlyField()
    stock_value = serializers.ReadOnlyField()
    is_low_stock = serializers.ReadOnlyField()

    class Meta:
        model = StockItem
        fields = "__all__"


class StockPurchaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockPurchase
        fields = "__all__"


class StockSaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockSale
        fields = "__all__"


class WarehouseStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = WarehouseStock
        fields = "__all__"