from rest_framework import serializers
from .models import Company, Item, Invoice, InvoiceItem


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = "__all__"


class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = "__all__"


class InvoiceItemSerializer(serializers.ModelSerializer):
    item_name = serializers.CharField(source="item.item_name", read_only=True)
    manufacturer_part_number = serializers.CharField(
        source="item.manufacturer_part_number",
        read_only=True
    )

    class Meta:
        model = InvoiceItem
        fields = "__all__"
        read_only_fields = [
            "amount",
            "tax_amount",
            "total_amount_with_gst",
        ]


class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True)
    company_details = CompanySerializer(source="company", read_only=True)

    class Meta:
        model = Invoice
        fields = "__all__"
        read_only_fields = [
            "invoice_no",
            "taxable_value",
            "tax_amount",
            "round_off",
            "grand_total",
            "amount_in_words",
        ]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        invoice = Invoice.objects.create(**validated_data)

        for item_data in items_data:
            InvoiceItem.objects.create(invoice=invoice, **item_data)

        invoice.calculate_totals()
        invoice.save()

        return invoice

    def update(self, instance, validated_data):
        items_data = validated_data.pop("items", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        if items_data is not None:
            instance.items.all().delete()

            for item_data in items_data:
                InvoiceItem.objects.create(invoice=instance, **item_data)

        instance.calculate_totals()
        instance.save()

        return instance