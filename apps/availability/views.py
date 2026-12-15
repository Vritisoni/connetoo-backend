from rest_framework import generics
from rest_framework.exceptions import ValidationError

from .models import SellerAvailability, SellerWorkingHours

from .serializers import (
    SellerAvailabilitySerializer,
    SellerWorkingHoursSerializer
)

from .permissions import IsSeller


class MyAvailabilityView(generics.RetrieveUpdateAPIView):

    serializer_class = SellerAvailabilitySerializer
    permission_classes = [IsSeller]

    def get_object(self):

        seller = self.request.user.seller_profile

        availability, created = SellerAvailability.objects.get_or_create(
            seller=seller
        )

        return availability


class MyWorkingHoursView(generics.ListCreateAPIView):

    serializer_class = SellerWorkingHoursSerializer
    permission_classes = [IsSeller]

    def get_queryset(self):

        seller = self.request.user.seller_profile

        return SellerWorkingHours.objects.filter(
            seller=seller
        )

    def perform_create(self, serializer):

        seller = self.request.user.seller_profile

        serializer.save(seller=seller)


class WorkingHoursDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = SellerWorkingHoursSerializer
    permission_classes = [IsSeller]

    def get_queryset(self):

        seller = self.request.user.seller_profile

        return SellerWorkingHours.objects.filter(
            seller=seller
        )