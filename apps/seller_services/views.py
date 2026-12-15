from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.exceptions import ValidationError

from .models import SellerService
from .serializers import SellerServiceSerializer


# Seller: Add service and see own services

class MySellerServicesView(generics.ListCreateAPIView):

    serializer_class = SellerServiceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        try:
            seller = self.request.user.seller_profile
        except Exception:
            return SellerService.objects.none()

        return SellerService.objects.filter(
            seller=seller
        ).select_related("category", "seller")

    def perform_create(self, serializer):

        seller = getattr(
            self.request.user,
            "seller_profile",
            None
        )

        if seller is None:
            raise ValidationError(
                "Please create your seller profile first."
            )

        serializer.save(seller=seller)


# Seller: View, update and deactivate own service

class SellerServiceDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = SellerServiceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        try:
            seller = self.request.user.seller_profile
        except Exception:
            return SellerService.objects.none()

        return SellerService.objects.filter(
            seller=seller
        ).select_related("category", "seller")

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=["is_active"])


# Customer: Browse active services

class BrowseServicesView(generics.ListAPIView):

    serializer_class = SellerServiceSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return SellerService.objects.filter(
            is_active=True,
            category__is_active=True,
            seller__approval_status="approved"
        ).select_related(
            "category",
            "seller"
        )