from rest_framework.routers import DefaultRouter
from .views import SupplierQuotationViewSet

router = DefaultRouter()
router.register(r'supplier-quotations', SupplierQuotationViewSet, basename='supplier-quotation')

urlpatterns = router.urls