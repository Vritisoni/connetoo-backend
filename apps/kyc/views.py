from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from rest_framework.parsers import MultiPartParser, FormParser

from .models import SellerKYC
from .serializers import SellerKYCSerializer
from .permissions import IsAdminRole


class MyKYCView(generics.ListCreateAPIView):

    serializer_class = SellerKYCSerializer
    permission_classes = [IsAuthenticated]

    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        try:
            seller = self.request.user.seller_profile
        except Exception:
            return SellerKYC.objects.none()

        return SellerKYC.objects.filter(seller=seller)

    def perform_create(self, serializer):

        try:
            seller = self.request.user.seller_profile
        except Exception:
            raise ValidationError(
                "Please create your seller profile first."
            )

        if SellerKYC.objects.filter(seller=seller).exists():
            raise ValidationError(
                "You have already submitted your KYC."
            )

        serializer.save(seller=seller)



class AdminKYCListView(generics.ListAPIView):
    serializer_class = SellerKYCSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]

    def get_queryset(self):
        status_filter = self.request.query_params.get("status")

        queryset = SellerKYC.objects.select_related("seller", "seller__user")

        if status_filter:
            queryset = queryset.filter(status=status_filter)

        return queryset




from django.utils import timezone


class AdminKYCReviewView(generics.UpdateAPIView):
    serializer_class = SellerKYCSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]
    queryset = SellerKYC.objects.select_related("seller", "seller__user")

    def update(self, request, *args, **kwargs):
        kyc = self.get_object()

        if kyc.status != "pending":
            return Response(
                {"error": "Only pending KYC can be reviewed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        decision = request.data.get("decision")
        remarks = request.data.get("admin_remarks", "")

        if decision not in ["approved", "rejected"]:
            return Response(
                {"error": "Decision must be approved or rejected."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if decision == "rejected" and not remarks.strip():
            return Response(
                {"error": "Remarks are required when rejecting KYC."},
                status=status.HTTP_400_BAD_REQUEST
            )

        kyc.status = decision
        kyc.admin_remarks = remarks
        kyc.reviewed_at = timezone.now()
        kyc.save()

        # Update seller approval status
        seller = kyc.seller
        seller.approval_status = decision
        seller.save(update_fields=["approval_status"])

        return Response({
            "message": f"KYC {decision} successfully.",
            "kyc": SellerKYCSerializer(kyc).data
        })
