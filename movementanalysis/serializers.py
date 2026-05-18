from rest_framework import serializers
from .models import MovementInward, MovementOutward


class MovementInwardSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovementInward
        fields = "__all__"
        read_only_fields = ["average_purchase", "created_at"]


class MovementOutwardSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovementOutward
        fields = "__all__"
        read_only_fields = ["average_selling", "created_at"]