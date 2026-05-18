from rest_framework import serializers
from .models import PurchaseOrder, PurchaseOrderItem
from decimal import Decimal


class PurchaseOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseOrderItem
        fields = [
            "id",
            "sno",
            "manufacturer",
            "mpn",
            "description",
            "date_code",
            "pack_type",
            "unit_price",
            "quantity",
            "total",
        ]
        read_only_fields = ["id", "total"]


class PurchaseOrderSerializer(serializers.ModelSerializer):
    items = PurchaseOrderItemSerializer(many=True)

    class Meta:
        model = PurchaseOrder
        fields = "__all__"
        read_only_fields = [
            "id",
            "purchase_order_number",
            "subtotal",
            "gst_amount",
            "total_amount",
            "created_at",
        ]

    def create(self, validated_data):
        items_data = validated_data.pop("items", [])

        purchase_order = PurchaseOrder.objects.create(**validated_data)

        subtotal = 0

        for item_data in items_data:
            unit_price = item_data.get("unit_price", 0)
            quantity = item_data.get("quantity", 1)
            item_data["total"] = unit_price * quantity

            item = PurchaseOrderItem.objects.create(
                purchase_order=purchase_order,
                **item_data
            )

            subtotal += item.total

        gst_amount = subtotal * Decimal("0.18")

        purchase_order.subtotal = subtotal
        purchase_order.gst_amount = gst_amount
        purchase_order.total_amount = subtotal + gst_amount + purchase_order.round_off
        purchase_order.save()

        return purchase_order