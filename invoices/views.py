from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import Company, Item, Invoice
from .serializers import CompanySerializer, ItemSerializer, InvoiceSerializer


class APIResponse:
    @staticmethod
    def success(message, data=None, status_code=200):
        return Response({
            "success": True,
            "status_code": status_code,
            "message": message,
            "data": data,
            "error": None,
        }, status=status_code)

    @staticmethod
    def error(message, error=None, status_code=400):
        return Response({
            "success": False,
            "status_code": status_code,
            "message": message,
            "data": None,
            "error": error,
        }, status=status_code)


class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticated]


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all().order_by("-id")
    serializer_class = ItemSerializer
    permission_classes = [permissions.IsAuthenticated]


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all().order_by("-id")
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return APIResponse.success(
            "Invoices retrieved successfully",
            serializer.data
        )

    def retrieve(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object())
        return APIResponse.success(
            "Invoice retrieved successfully",
            serializer.data
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            invoice = serializer.save()
            return APIResponse.success(
                "Invoice created successfully",
                self.get_serializer(invoice).data,
                201
            )

        return APIResponse.error(
            "Invoice validation failed",
            serializer.errors,
            400
        )

    def update(self, request, *args, **kwargs):
        invoice = self.get_object()
        serializer = self.get_serializer(invoice, data=request.data)

        if serializer.is_valid():
            invoice = serializer.save()
            return APIResponse.success(
                "Invoice updated successfully",
                self.get_serializer(invoice).data
            )

        return APIResponse.error(
            "Invoice update failed",
            serializer.errors,
            400
        )

    def partial_update(self, request, *args, **kwargs):
        invoice = self.get_object()
        serializer = self.get_serializer(invoice, data=request.data, partial=True)

        if serializer.is_valid():
            invoice = serializer.save()
            return APIResponse.success(
                "Invoice partially updated successfully",
                self.get_serializer(invoice).data
            )

        return APIResponse.error(
            "Invoice partial update failed",
            serializer.errors,
            400
        )

    def destroy(self, request, *args, **kwargs):
        invoice = self.get_object()
        invoice.delete()

        return APIResponse.success(
            "Invoice deleted successfully"
        )