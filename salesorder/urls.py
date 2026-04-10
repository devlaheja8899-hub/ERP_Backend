from rest_framework.routers import DefaultRouter
from .views import SalesOrderViewSet

router = DefaultRouter()
router.register(r'salesorders', SalesOrderViewSet, basename='salesorders')

urlpatterns = router.urls