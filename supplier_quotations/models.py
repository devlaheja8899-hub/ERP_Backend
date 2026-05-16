from django.db import models
from django.utils import timezone


class SupplierQuotation(models.Model):
    CURRENCY_CHOICES = [
        ('INR', 'INR'),
        ('USD', 'USD'),
    ]

    quote_number = models.CharField(
        max_length=20,
        unique=True,
        blank=True
    )  # SQ-2026-001

    company_name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255)
    email = models.EmailField()

    rfq_reference_no = models.CharField(max_length=100)
    quotation_date = models.DateField(default=timezone.now)
    validity_date = models.DateField()

    currency = models.CharField(
        max_length=3,
        choices=CURRENCY_CHOICES,
        default='INR'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.quote_number

    def save(self, *args, **kwargs):
        if not self.quote_number:
            year = timezone.now().year
            last_quote = SupplierQuotation.objects.filter(
                quote_number__startswith=f"SQ-{year}"
            ).order_by('-id').first()

            if last_quote:
                last_number = int(last_quote.quote_number.split('-')[-1])
                new_number = last_number + 1
            else:
                new_number = 1

            self.quote_number = f"SQ-{year}-{str(new_number).zfill(3)}"

        super().save(*args, **kwargs)


class QuotationItem(models.Model):
    quotation = models.ForeignKey(
        SupplierQuotation,
        related_name="items",
        on_delete=models.CASCADE
    )

    manufacturer = models.CharField(max_length=255)
    mpn = models.CharField(max_length=255)
    description = models.TextField()
    date_code = models.CharField(max_length=50)

    quantity = models.PositiveIntegerField()
    lead_time = models.CharField(max_length=100)
    moq = models.PositiveIntegerField()

    def __str__(self):
        return self.mpn


class QuotationCommercialTerms(models.Model):
    quotation = models.OneToOneField(
        SupplierQuotation,
        related_name="commercial_terms",
        on_delete=models.CASCADE
    )

    incoterms = models.CharField(max_length=100)
    payment_terms = models.CharField(max_length=255)
    shipping_days = models.PositiveIntegerField()
    quality_authenticity_terms = models.TextField()


class SupplierPriceComparison(models.Model):
    quotation = models.ForeignKey(
        SupplierQuotation,
        related_name="price_comparisons",
        on_delete=models.CASCADE
    )

    supplier = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    lead_time = models.CharField(max_length=100)


class SupplierPriceHistory(models.Model):
    supplier = models.CharField(max_length=255)
    mpn = models.CharField(max_length=255)

    price = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3)
    quotation_date = models.DateField()

    quotation = models.ForeignKey(
        SupplierQuotation,
        on_delete=models.SET_NULL,
        null=True
    )