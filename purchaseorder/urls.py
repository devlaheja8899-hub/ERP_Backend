from rest_framework.routers import DefaultRouter
from .views import PurchaseOrderViewSet

router = DefaultRouter()
router.register(r'purchaseorders', PurchaseOrderViewSet, basename='purchaseorders')

urlpatterns = router.urls