from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import MovementInward, MovementOutward
from .serializers import MovementInwardSerializer, MovementOutwardSerializer


class MovementInwardViewSet(viewsets.ModelViewSet):
    queryset = MovementInward.objects.all().order_by("-id")
    serializer_class = MovementInwardSerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return Response({
            "success": True,
            "status_code": 200,
            "message": "Movement inward records retrieved successfully",
            "data": serializer.data,
            "error": None
        })


class MovementOutwardViewSet(viewsets.ModelViewSet):
    queryset = MovementOutward.objects.all().order_by("-id")
    serializer_class = MovementOutwardSerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return Response({
            "success": True,
            "status_code": 200,
            "message": "Movement outward records retrieved successfully",
            "data": serializer.data,
            "error": None
        })