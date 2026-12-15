from django.db import transaction
from rest_framework import serializers

from .models import CustomerAddress


# class CustomerAddressSerializer(serializers.ModelSerializer):

#     class Meta:
#         model = CustomerAddress
#         fields = [
#             "id",
#             "label",
#             "full_name",
#             "phone",
#             "address_line1",
#             "address_line2",
#             "landmark",
#             "city",
#             "state",
#             "pincode",
#             "latitude",
#             "longitude",
#             "is_default",
#             "created_at",
#             "updated_at",
#         ]

#         read_only_fields = [
#             "id",
#             "created_at",
#             "updated_at",
#         ]

#     def validate(self, attrs):
#         latitude = attrs.get(
#             "latitude",
#             self.instance.latitude if self.instance else None
#         )

#         longitude = attrs.get(
#             "longitude",
#             self.instance.longitude if self.instance else None
#         )

#         if (latitude is None) != (longitude is None):
#             raise serializers.ValidationError(
#                 "Latitude and longitude must be provided together."
#             )

#         if latitude is not None and not -90 <= latitude <= 90:
#             raise serializers.ValidationError({
#                 "latitude": "Latitude must be between -90 and 90."
#             })

#         if longitude is not None and not -180 <= longitude <= 180:
#             raise serializers.ValidationError({
#                 "longitude": "Longitude must be between -180 and 180."
#             })

#         return attrs

#     @transaction.atomic
#     def create(self, validated_data):
#         customer = self.context["request"].user

#         if validated_data.get("is_default", False):
#             CustomerAddress.objects.filter(
#                 customer=customer,
#                 is_default=True
#             ).update(is_default=False)

#         return CustomerAddress.objects.create(
#             customer=customer,
#             **validated_data
#         )

#     @transaction.atomic
#     def update(self, instance, validated_data):
#         if validated_data.get("is_default", instance.is_default):
#             CustomerAddress.objects.filter(
#                 customer=instance.customer,
#                 is_default=True
#             ).exclude(pk=instance.pk).update(is_default=False)

#         return super().update(instance, validated_data)

class CustomerAddressSerializer(serializers.ModelSerializer):
    # Yeh do lines add karni hain taaki location screen se bina name/phone ke bhi data save ho sake
    full_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    phone = serializers.CharField(max_length=15, required=False, allow_blank=True)

    class Meta:
        model = CustomerAddress
        fields = [
            "id",
            "label",
            "full_name",
            "phone",
            "address_line1",
            "address_line2",
            "landmark",
            "city",
            "state",
            "pincode",
            "latitude",
            "longitude",
            "is_default",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        latitude = attrs.get(
            "latitude",
            self.instance.latitude if self.instance else None
        )

        longitude = attrs.get(
            "longitude",
            self.instance.longitude if self.instance else None
        )

        if (latitude is None) != (longitude is None):
            raise serializers.ValidationError(
                "Latitude and longitude must be provided together."
            )

        if latitude is not None and not -90 <= latitude <= 90:
            raise serializers.ValidationError({
                "latitude": "Latitude must be between -90 and 90."
            })

        if longitude is not None and not -180 <= longitude <= 180:
            raise serializers.ValidationError({
                "longitude": "Longitude must be between -180 and 180."
            })

        return attrs

    @transaction.atomic
    def create(self, validated_data):
        customer = self.context["request"].user

        if validated_data.get("is_default", False):
            CustomerAddress.objects.filter(
                customer=customer,
                is_default=True
            ).update(is_default=False)

        return CustomerAddress.objects.create(
            customer=customer,
            **validated_data
        )

    @transaction.atomic
    def update(self, instance, validated_data):
        if validated_data.get("is_default", instance.is_default):
            CustomerAddress.objects.filter(
                customer=instance.customer,
                is_default=True
            ).exclude(pk=instance.pk).update(is_default=False)

        return super().update(instance, validated_data)


from apps.accounts.models import SellerProfile


class SellerLocationSerializer(serializers.ModelSerializer):

    class Meta:
        model = SellerProfile
        fields = [
            "latitude",
            "longitude",
            "service_radius_km",
        ]

    def validate(self, attrs):
        latitude = attrs.get(
            "latitude",
            self.instance.latitude
        )

        longitude = attrs.get(
            "longitude",
            self.instance.longitude
        )

        if (latitude is None) != (longitude is None):
            raise serializers.ValidationError(
                "Latitude and longitude must be provided together."
            )

        if latitude is not None and not -90 <= latitude <= 90:
            raise serializers.ValidationError({
                "latitude": "Latitude must be between -90 and 90."
            })

        if longitude is not None and not -180 <= longitude <= 180:
            raise serializers.ValidationError({
                "longitude": "Longitude must be between -180 and 180."
            })

        radius = attrs.get(
            "service_radius_km",
            self.instance.service_radius_km
        )

        if radius <= 0:
            raise serializers.ValidationError({
                "service_radius_km": "Service radius must be greater than zero."
            })

        return attrs