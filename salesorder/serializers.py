from rest_framework import serializers
from .models import SalesOrder, SalesOrderItem

class SalesOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalesOrderItem
        fields = "__all__"
        read_only_fields = ['total']

class SalesOrderSerializer(serializers.ModelSerializer):
    items = SalesOrderItemSerializer(many=True)

    class Meta:
        model = SalesOrder
        fields = "__all__"
        read_only_fields = ['sales_order_number']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        sales_order = SalesOrder.objects.create(**validated_data)

        subtotal = 0
        for item_data in items_data:
            item = SalesOrderItem.objects.create(
                sales_order=sales_order, **item_data
            )
            subtotal += item.total

        sales_order.subtotal = subtotal
        sales_order.gst_amount = subtotal * 0.18
        sales_order.total_amount = sales_order.subtotal + sales_order.gst_amount
        sales_order.save()

        return sales_order