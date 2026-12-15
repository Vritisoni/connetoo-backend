from rest_framework import serializers
from .models import SellerService
from apps.categories.models import Category


class SellerServiceSerializer(serializers.ModelSerializer):

    seller = serializers.IntegerField(
        source="seller.user_id",
        read_only=True
    )

    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    class Meta:
        model = SellerService

        fields = [
            "id",
            "seller",
            "category",
            "category_name",
            "name",
            "description",
            "image_url",
            "duration_minutes",
            "is_active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "seller",
            "category_name",
            "created_at",
            "updated_at",
        ]

    def validate_category(self, value):

        if not value.is_active:
            raise serializers.ValidationError(
                "This category is inactive."
            )

        if value.parent_id is not None:
            if not value.parent.is_active:
                raise serializers.ValidationError(
                    "Parent category is inactive."
                )

        return value

    def validate_duration_minutes(self, value):

        if value is not None and value <= 0:
            raise serializers.ValidationError(
                "Duration must be greater than zero."
            )

        return value

    def validate(self, attrs):

        if self.instance:
            seller = self.instance.seller
        else:
            seller = getattr(
                self.context["request"].user,
                "seller_profile",
                None
            )

        if seller is None:
                raise serializers.ValidationError(
                    "Please create your seller profile first."
                )

        category = attrs.get(
            "category",
            self.instance.category if self.instance else None
        )

        name = attrs.get(
            "name",
            self.instance.name if self.instance else None
        )

        if name and category:
            queryset = SellerService.objects.filter(
                seller=seller,
                category=category,
                name__iexact=name
            )

            if self.instance:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise serializers.ValidationError({
                    "name": "You have already added this service."
                })

        return attrs