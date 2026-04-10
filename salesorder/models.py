from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class SalesOrder(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Order'),
        ('processed', 'Processed Order'),
        ('shipped', 'Shipped Order'),
    ]

    sales_order_number = models.CharField(max_length=30, unique=True, blank=True)
    sales_order_date = models.DateField(default=timezone.now)

    customer_name = models.CharField(max_length=255)
    quotation_reference = models.CharField(max_length=100, blank=True, null=True)
    customer_po_number = models.CharField(max_length=100, blank=True, null=True)

    sales_person = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="sales_orders"
    )

    # Customer Details
    billing_address = models.TextField()
    shipping_address = models.TextField()
    gst_number = models.CharField(max_length=20)
    contact_person = models.CharField(max_length=100)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20)

    # Pricing Summary
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    gst_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    round_off = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    # Delivery Details
    delivery_date = models.DateField()
    dispatch_mode = models.CharField(max_length=100)

    # Payment Terms (placeholder)
    payment_terms = models.TextField(blank=True, null=True)

    # Order Status
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.sales_order_number:
            year = timezone.now().year
            last_order = SalesOrder.objects.filter(
                sales_order_number__startswith=f"VISO-{year}"
            ).order_by('-id').first()

            if last_order:
                last_number = int(last_order.sales_order_number.split('-')[-1])
                new_number = last_number + 1
            else:
                new_number = 1

            self.sales_order_number = f"VISO-{year}-{str(new_number).zfill(3)}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.sales_order_number


class SalesOrderItem(models.Model):
    sales_order = models.ForeignKey(
        SalesOrder, on_delete=models.CASCADE, related_name="items"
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
        return f"{self.mpn} - {self.sales_order.sales_order_number}"
    