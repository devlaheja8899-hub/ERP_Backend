from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovementInwardViewSet, MovementOutwardViewSet

router = DefaultRouter()

router.register(
    r"movement-inward",
    MovementInwardViewSet,
    basename="movement-inward"
)

router.register(
    r"movement-outward",
    MovementOutwardViewSet,
    basename="movement-outward"
)

urlpatterns = [
    path("", include(router.urls)),
]