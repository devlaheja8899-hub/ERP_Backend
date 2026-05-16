from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StockItemViewSet,
    LowStockViewSet,
    StockPurchaseViewSet,
    StockSaleViewSet,
    WarehouseStockViewSet,
)

router = DefaultRouter()
router.register("items", StockItemViewSet, basename="stock-items")
router.register("low-stock-alerts", LowStockViewSet, basename="low-stock-alerts")
router.register("purchases", StockPurchaseViewSet, basename="stock-purchases")
router.register("sales", StockSaleViewSet, basename="stock-sales")
router.register("warehouses", WarehouseStockViewSet, basename="warehouse-stock")

urlpatterns = [
    path("", include(router.urls)),
]