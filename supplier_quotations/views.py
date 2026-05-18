from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import SupplierQuotation
from .serializers import SupplierQuotationSerializer


class SupplierQuotationViewSet(viewsets.ModelViewSet):
    queryset = SupplierQuotation.objects.all().order_by('-id')
    serializer_class = SupplierQuotationSerializer