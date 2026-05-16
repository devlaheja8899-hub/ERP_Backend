from django.db import models
from django.utils import timezone
from decimal import Decimal
from num2words import num2words



class Company(models.Model):
    company_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="company_logos/", blank=True, null=True)
    address = models.TextField()
    gst_no = models.CharField(max_length=20)
    state_name = models.CharField(max_length=100)
    state_code = models.CharField(max_length=10)
    cin_no = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField()
    contact_no = models.CharField(max_length=20)
    pan_no = models.CharField(max_length=20)
    bank_details = models.TextField()

    def __str__(self):
        return self.company_name


class Item(models.Model):
    CATEGORY_CHOICES = [
        ("resistors", "Resistors"),
        ("capacitors", "Capacitors"),
        ("ics", "ICs"),
        ("conductor", "Conductor"),
        ("diode", "Diode"),
        ("connectors", "Connectors"),
        ("mosfets", "Mosfets"),
    ]

    SALES_UNIT_CHOICES = [
        ("reel", "Reel"),
        ("tray", "Tray"),
    ]

    item_id = models.CharField(max_length=50, unique=True)
    item_name = models.CharField(max_length=255)
    manufacturer_part_number = models.CharField(max_length=255)
    manufacturer_name = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    stock_quantity = models.PositiveIntegerField(default=0)
    last_purchase_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    minimum_order_quantity = models.PositiveIntegerField(default=0)
    sales_unit = models.CharField(max_length=20, choices=SALES_UNIT_CHOICES)
    datasheet_link = models.URLField(blank=True, null=True)
    hsn_code = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.item_name} - {self.manufacturer_part_number}"


class Invoice(models.Model):
    PAYMENT_MODE_CHOICES = [
        ("cash", "Cash"),
        ("bank_transfer", "Bank Transfer"),
        ("upi", "UPI"),
        ("cheque", "Cheque"),
        ("credit", "Credit"),
    ]

    invoice_no = models.CharField(max_length=30, unique=True, blank=True)

    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name="invoices",
        blank=True,
        null=True,
    )

    buyer_name = models.CharField(max_length=255, blank=True, null=True)
    buyer_address = models.TextField(null=True, blank=True)
    buyer_gst_no = models.CharField(max_length=20, blank=True, null=True)
    buyer_product_name = models.CharField(max_length=255, blank=True, null=True)
    buyer_gst_details = models.TextField(blank=True, null=True)
    buyer_pan_no = models.CharField(max_length=20, blank=True, null=True)
    buyer_state_name = models.CharField(max_length=100, blank=True, null=True)
    buyer_state_code = models.CharField(max_length=10, blank=True, null=True)

    contact_person_name = models.CharField(max_length=255, blank=True, null=True)
    contact_person_number = models.CharField(max_length=20, blank=True, null=True)

    e_way_bill_no = models.CharField(max_length=100, blank=True, null=True)
    e_invoice_no = models.CharField(max_length=100, blank=True, null=True)

    invoice_date = models.DateField(default=timezone.now)
    due_date = models.DateField(blank=True, null=True)

    mode_of_payment = models.CharField(
        max_length=50,
        choices=PAYMENT_MODE_CHOICES,
        blank=True,
        null=True,
    )
    delivery_note = models.CharField(max_length=255, blank=True, null=True)

    dispatch_no = models.CharField(max_length=100, blank=True, null=True)
    dispatch_date = models.DateField(blank=True, null=True)
    courier_name = models.CharField(max_length=255, blank=True, null=True)
    dispatch_mode = models.CharField(max_length=100, blank=True, null=True)

    customer_po_no = models.CharField(max_length=100, blank=True, null=True)
    customer_po_date = models.DateField(blank=True, null=True)

    shipping = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    taxable_value = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    round_off = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    grand_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    amount_in_words = models.CharField(max_length=500, blank=True, null=True)

    terms_and_conditions = models.TextField(blank=True, null=True)

    prepared_by = models.CharField(max_length=255, blank=True, null=True)
    verified_by = models.CharField(max_length=255, blank=True, null=True)
    authorized_signature = models.CharField(max_length=255, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def generate_invoice_no(self):
        year = timezone.now().year
        prefix = f"VIINV-{year}-"

        last_invoice = Invoice.objects.filter(
            invoice_no__startswith=prefix
        ).order_by("-id").first()

        if last_invoice:
            last_number = int(last_invoice.invoice_no.split("-")[-1])
            new_number = last_number + 1
        else:
            new_number = 1

        return f"{prefix}{new_number:03d}"

    def calculate_totals(self):
        items = self.items.all()

        taxable = sum(item.amount for item in items)
        tax = sum(item.tax_amount for item in items)

        total_before_round = taxable + tax + self.shipping
        rounded_total = total_before_round.quantize(Decimal("1"))
        round_off = rounded_total - total_before_round

        self.taxable_value = taxable
        self.tax_amount = tax
        self.round_off = round_off
        self.grand_total = rounded_total

        self.amount_in_words = (
            num2words(int(rounded_total), lang="en_IN").title()
            + " Rupees Only"
        )

    def save(self, *args, **kwargs):
        if not self.invoice_no:
            self.invoice_no = self.generate_invoice_no()

        super().save(*args, **kwargs)

    def __str__(self):
        return self.invoice_no


class InvoiceItem(models.Model):
    GST_TYPE_CHOICES = [
        ("igst", "IGST"),
        ("cgst_sgst", "CGST + SGST"),
    ]

    IGST_CHOICES = [
        (Decimal("5.00"), "5%"),
        (Decimal("12.00"), "12%"),
        (Decimal("14.00"), "14%"),
        (Decimal("18.00"), "18%"),
    ]

    CGST_CHOICES = [
        (Decimal("2.50"), "2.5%"),
        (Decimal("6.00"), "6%"),
        (Decimal("7.00"), "7%"),
        (Decimal("9.00"), "9%"),
    ]

    SGST_CHOICES = [
        (Decimal("2.50"), "2.5%"),
        (Decimal("6.00"), "6%"),
        (Decimal("7.00"), "7%"),
        (Decimal("9.00"), "9%"),
    ]

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="items"
    )

    item = models.ForeignKey(
        Item,
        on_delete=models.PROTECT,
        related_name="invoice_items",
        blank=True,
        null=True,
    )

    sno = models.PositiveIntegerField(blank=True, null=True)
    description_of_goods = models.TextField(blank=True, null=True)
    hsn_code = models.CharField(max_length=20)

    quantity = models.PositiveIntegerField()
    rate = models.DecimalField(max_digits=12, decimal_places=2)

    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_amount_with_gst = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    gst_type = models.CharField(
        max_length=20,
        choices=GST_TYPE_CHOICES,
        blank=True,
        null=True,
    )

    igst = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        choices=IGST_CHOICES,
        default=0
    )

    cgst = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        choices=CGST_CHOICES,
        default=0
    )

    sgst = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        choices=SGST_CHOICES,
        default=0
    )

    tax_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    manufacturer_name = models.CharField(max_length=255, blank=True, null=True)
    date_code = models.CharField(max_length=100, blank=True, null=True)
    customer_item_code = models.CharField(max_length=100, blank=True, null=True)

    def calculate_item_total(self):
        self.amount = self.quantity * self.rate

        if self.gst_type == "igst":
            self.tax_amount = self.amount * self.igst / Decimal("100")
        else:
            self.tax_amount = self.amount * (self.cgst + self.sgst) / Decimal("100")

        self.total_amount_with_gst = self.amount + self.tax_amount

    def save(self, *args, **kwargs):
        self.calculate_item_total()
        super().save(*args, **kwargs)

        self.invoice.calculate_totals()
        self.invoice.save()

    def __str__(self):
        return f"{self.invoice.invoice_no} - {self.item.item_name}"