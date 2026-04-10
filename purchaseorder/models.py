from django.db import models
from django.utils import timezone

class PurchaseOrder(models.Model):

    STATUS_CHOICES = [
        ('received', 'Order Received'),
        ('processed', 'Under Process'),
        ('shipped', 'Shipped from Supplier'),
    ]

    # Auto-generated PO number
    purchase_order_number = models.CharField(max_length=30, unique=True, blank=True)
    purchase_order_date = models.DateField(default=timezone.now)

    # Supplier & Reference
    supplier_company_name = models.CharField(max_length=255)
    salesorder_reference = models.CharField(max_length=100, blank=True, null=True)
    buyer_name = models.CharField(max_length=100)

    expected_delivery_date = models.DateField()

    # Supplier Details
    supplier_address = models.TextField()
    contact_person = models.CharField(max_length=100)
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField()

    # Pricing Summary
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    gst_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    round_off = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # Delivery & Payment Terms (placeholder)
    delivery_terms = models.TextField(blank=True, null=True)
    payment_terms = models.TextField(blank=True, null=True)

    # Status Tracking
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='processed'
    )

    # Docket / Tracking
    docket_tracking_number = models.CharField(max_length=100, blank=True, null=True)

    # Reorder & Auto Purchase (future use)
    reorder_flag = models.BooleanField(default=False)
    auto_purchase_suggestion = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.purchase_order_number:
            year = timezone.now().year
            last_po = PurchaseOrder.objects.filter(
                purchase_order_number__startswith=f"VIPO-{year}"
            ).order_by('-id').first()

            if last_po:
                last_number = int(last_po.purchase_order_number.split('-')[-1])
                new_number = last_number + 1
            else:
                new_number = 1

            self.purchase_order_number = f"VIPO-{year}-{str(new_number).zfill(3)}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.purchase_order_number


class PurchaseOrderItem(models.Model):
    purchase_order = models.ForeignKey(
        PurchaseOrder, on_delete=models.CASCADE, related_name="items"
    )

    sno = models.PositiveIntegerField()
    manufacturer = models.CharField(max_length=100)
    mpn = models.CharField(max_length=100)
    description = models.TextField()
    date_code = models.CharField(max_length=50)
    pack_type = models.CharField(max_length=50)

    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    total = models.DecimalField(max_digits=12, decimal_places=2)

    def save(self, *args, **kwargs):
        self.total = self.unit_price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.mpn} - {self.purchase_order.purchase_order_number}"