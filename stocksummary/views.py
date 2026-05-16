from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django.db import models
from .models import StockItem, StockPurchase, StockSale, WarehouseStock
from .serializers import (
    StockItemSerializer,
    StockPurchaseSerializer,
    StockSaleSerializer,
    WarehouseStockSerializer,
)


class StockItemViewSet(viewsets.ModelViewSet):
    queryset = StockItem.objects.all().order_by("-id")
    serializer_class = StockItemSerializer
    permission_classes = [IsAuthenticated]


class LowStockViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = StockItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return StockItem.objects.filter(stock__lte=models.F("minimum_stock"))


class StockPurchaseViewSet(viewsets.ModelViewSet):
    queryset = StockPurchase.objects.all().order_by("-id")
    serializer_class = StockPurchaseSerializer
    permission_classes = [IsAuthenticated]


class StockSaleViewSet(viewsets.ModelViewSet):
    queryset = StockSale.objects.all().order_by("-id")
    serializer_class = StockSaleSerializer
    permission_classes = [IsAuthenticated]


class WarehouseStockViewSet(viewsets.ModelViewSet):
    queryset = WarehouseStock.objects.all().order_by("-id")
    serializer_class = WarehouseStockSerializer
    permission_classes = [IsAuthenticated]