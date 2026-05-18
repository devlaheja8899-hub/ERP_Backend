from rest_framework import serializers
from .models import (
    SupplierQuotation,
    QuotationItem,
    QuotationCommercialTerms,
    SupplierPriceComparison,
    SupplierPriceHistory
)


class QuotationItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuotationItem
        fields = '__all__'


class QuotationCommercialTermsSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuotationCommercialTerms
        fields = '__all__'


class SupplierPriceComparisonSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierPriceComparison
        fields = '__all__'


class SupplierPriceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierPriceHistory
        fields = '__all__'


class SupplierQuotationSerializer(serializers.ModelSerializer):
    items = QuotationItemSerializer(many=True, read_only=True)
    commercial_terms = QuotationCommercialTermsSerializer(read_only=True)
    price_comparisons = SupplierPriceComparisonSerializer(many=True, read_only=True)

    class Meta:
        model = SupplierQuotation
        fields = '__all__'