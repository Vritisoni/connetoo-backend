from rest_framework import serializers

from .models import SellerProfile, CustomerProfile

class SendOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(
        max_length=15,
        min_length=10
    )

    def validate_phone(self, value):
        value = value.strip()

        if not value.replace("+", "").isdigit():
            raise serializers.ValidationError(
                "Enter a valid phone number."
            )

        return value


class VerifyOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(max_length=16)
    otp = serializers.CharField(min_length=6, max_length=6)

    def validate_phone(self, value):
        value = value.strip()

        if not value.startswith("+") or not value[1:].isdigit():
            raise serializers.ValidationError(
                "Phone number must be in E.164 format, e.g. +919876543210"
            )

        if not 8 <= len(value[1:]) <= 15:
            raise serializers.ValidationError("Invalid phone number.")

        return value

    def validate_otp(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("OTP must contain only digits.")
        return value







class CustomerProfileSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source="user.phone", read_only=True)
    role = serializers.CharField(source="user.role", read_only=True)

    class Meta:
        model = CustomerProfile
        fields = [
            "id",
            "phone",
            "role",
            "full_name",
            "date_of_birth",
            "gender",
            "photo_url",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "phone", "role", "created_at", "updated_at"]



class SellerProfileSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source="user.phone", read_only=True)

    class Meta:
        model = SellerProfile
        fields = [
            "id",
            "phone",
            "business_name",
            "full_name",
            "bio",
            "experience_years",
            "service_radius_km",
            "latitude",
            "longitude",
            "is_available",
            "approval_status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "phone",
            "is_available",
            "approval_status",
            "created_at",
            "updated_at",
        ]

    def validate_experience_years(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Experience cannot be negative."
            )
        return value

    def validate_service_radius_km(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Service radius must be greater than zero."
            )
        return value