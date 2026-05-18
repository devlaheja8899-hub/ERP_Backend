from django.db import models
from django.utils import timezone


class MovementBase(models.Model):
    PACKAGE_CHOICES = [
        ("REEL", "Reel"),
        ("TRAY", "Tray"),
    ]

    CATEGORY_CHOICES = [
        ("INDUSTRIAL", "Industrial"),
        ("AUTOMOTIVE", "Automotive"),
        ("DEFENCE", "Defence"),
    ]

    item_description = models.TextField()
    mpn = models.CharField(max_length=100)

    package_type = models.CharField(
        max_length=20,
        choices=PACKAGE_CHOICES
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    date = models.DateField(default=timezone.now)

    rate = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    gross_profit_percent = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


class MovementInward(MovementBase):
    purchase_date = models.DateField(default=timezone.now)
    current_stock = models.PositiveIntegerField(default=0)

    total_quantity = models.PositiveIntegerField(default=0)
    total_amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0
    )

    average_purchase = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    def save(self, *args, **kwargs):
        if self.total_quantity > 0:
            self.average_purchase = self.total_amount / self.total_quantity
        else:
            self.average_purchase = 0

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Inward - {self.mpn}"


class MovementOutward(MovementBase):
    billing_date = models.DateField(default=timezone.now)
    total_stock_sell = models.PositiveIntegerField(default=0)

    total_quantity = models.PositiveIntegerField(default=0)
    total_amount = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0
    )

    average_selling = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    def save(self, *args, **kwargs):
        if self.total_quantity > 0:
            self.average_selling = self.total_amount / self.total_quantity
        else:
            self.average_selling = 0

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Outward - {self.mpn}"