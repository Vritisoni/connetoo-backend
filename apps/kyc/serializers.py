from rest_framework import serializers
from .models import SellerKYC


class SellerKYCSerializer(serializers.ModelSerializer):

    seller_name = serializers.CharField(
        source="seller.full_name",
        read_only=True
    )

    class Meta:
        model = SellerKYC

        fields = [
            "id",
            "seller",
            "seller_name",
            "document_type",
            "document_number_last4",
            "document_file",
            "selfie_file",
            "status",
            "admin_remarks",
            "submitted_at",
            "reviewed_at",
        ]

        read_only_fields = [
            "id",
            "seller",
            "seller_name",
            "status",
            "admin_remarks",
            "submitted_at",
            "reviewed_at",
        ]

    def validate_document_number_last4(self, value):
        if not value.isdigit() or len(value) != 4:
            raise serializers.ValidationError(
                "Please enter exactly 4 digits."
            )
        return value

    def validate(self, attrs):
        if self.instance and self.instance.status == "approved":
            raise serializers.ValidationError(
                "Approved KYC cannot be edited."
            )
        return attrs