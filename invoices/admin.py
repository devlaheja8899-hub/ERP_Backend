from django.contrib import admin
from .models import Company, Item, Invoice, InvoiceItem


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1
    readonly_fields = ("amount", "tax_amount", "total_amount_with_gst")


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("company_name", "gst_no", "state_name", "contact_no", "email")
    search_fields = ("company_name", "gst_no", "email")


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        "item_id",
        "item_name",
        "manufacturer_part_number",
        "manufacturer_name",
        "category",
        "stock_quantity",
        "hsn_code",
    )
    search_fields = (
        "item_id",
        "item_name",
        "manufacturer_part_number",
        "manufacturer_name",
        "hsn_code",
    )
    list_filter = ("category", "sales_unit")


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "invoice_no",
        "buyer_name",
        "invoice_date",
        "due_date",
        "grand_total",
        "mode_of_payment",
    )
    search_fields = ("invoice_no", "buyer_name", "buyer_gst_no", "customer_po_no")
    list_filter = ("invoice_date", "mode_of_payment", "buyer_state_name")
    readonly_fields = (
        "invoice_no",
        "taxable_value",
        "tax_amount",
        "round_off",
        "grand_total",
        "amount_in_words",
    )
    inlines = [InvoiceItemInline]


@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    list_display = (
        "invoice",
        "sno",
        "item",
        "quantity",
        "rate",
        "amount",
        "tax_amount",
        "total_amount_with_gst",
    )