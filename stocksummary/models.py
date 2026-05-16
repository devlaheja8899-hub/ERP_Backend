from django.db import models
from django.utils import timezone


class StockItem(models.Model):
    CATEGORY_CHOICES = [
        ("resistor", "Resistor"),
        ("capacitor", "Capacitor"),
        ("ic", "IC"),
        ("diode", "Diode"),
        ("connector", "Connector"),
        ("mosfet", "MOSFET"),
        ("conductor", "Conductor"),
    ]

    item_name = models.CharField(max_length=255)
    mpn = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    date_code = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    stock = models.IntegerField(default=0)
    reserved_stock = models.IntegerField(default=0)
    incoming_stock = models.IntegerField(default=0)
    minimum_stock = models.IntegerField(default=0)

    cost_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    sales_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    warehouse_location = models.CharField(max_length=255, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def available_stock(self):
        return self.stock - self.reserved_stock

    @property
    def total_stock(self):
        return self.stock + self.incoming_stock

    @property
    def stock_value(self):
        return self.stock * self.cost_price

    @property
    def is_low_stock(self):
        return self.available_stock <= self.minimum_stock

    def __str__(self):
        return f"{self.item_name} - {self.mpn}"


class StockPurchase(models.Model):
    item = models.ForeignKey(StockItem, on_delete=models.CASCADE, related_name="purchases")
    purchase_date = models.DateField(default=timezone.now)
    quantity = models.IntegerField()
    cost_price = models.DecimalField(max_digits=12, decimal_places=2)
    supplier_name = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Purchase - {self.item.item_name}"


class StockSale(models.Model):
    item = models.ForeignKey(StockItem, on_delete=models.CASCADE, related_name="sales")
    sale_date = models.DateField(default=timezone.now)
    quantity = models.IntegerField()
    sales_price = models.DecimalField(max_digits=12, decimal_places=2)
    customer_name = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Sale - {self.item.item_name}"


class WarehouseStock(models.Model):
    item = models.ForeignKey(StockItem, on_delete=models.CASCADE, related_name="warehouse_stocks")
    warehouse_name = models.CharField(max_length=255)
    stock_location = models.CharField(max_length=255)
    available_stock = models.IntegerField(default=0)
    reserved_stock = models.IntegerField(default=0)
    incoming_stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.item.item_name} - {self.warehouse_name}"