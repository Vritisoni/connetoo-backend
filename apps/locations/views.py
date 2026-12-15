from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import CustomerAddress
from .serializers import (
    CustomerAddressSerializer,
    SellerLocationSerializer,
)


class CustomerAddressListCreateView(generics.ListCreateAPIView):
    serializer_class = CustomerAddressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CustomerAddress.objects.filter(
            customer=self.request.user
        )


class CustomerAddressDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CustomerAddressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CustomerAddress.objects.filter(
            customer=self.request.user
        )


class SellerLocationView(generics.RetrieveUpdateAPIView):
    serializer_class = SellerLocationSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        seller = getattr(
            self.request.user,
            "seller_profile",
            None
        )

        if seller is None:
            raise PermissionDenied(
                "Only sellers can access this API."
            )

        return seller