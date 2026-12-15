from rest_framework import serializers


class NearbySellerSearchSerializer(serializers.Serializer):

    address_id = serializers.IntegerField(
        required=False,
        min_value=1
    )

    latitude = serializers.FloatField(
        required=False,
        min_value=-90,
        max_value=90
    )

    longitude = serializers.FloatField(
        required=False,
        min_value=-180,
        max_value=180
    )

    category_id = serializers.IntegerField(
        required=False,
        min_value=1
    )

    radius_km = serializers.FloatField(
        required=False,
        default=10,
        min_value=1,
        max_value=100
    )

    def validate(self, attrs):

        address_id = attrs.get("address_id")
        latitude = attrs.get("latitude")
        longitude = attrs.get("longitude")

        has_address = address_id is not None
        has_coordinates = (
            latitude is not None and longitude is not None
        )

        # Exactly one location method is required
        if has_address and has_coordinates:
            raise serializers.ValidationError(
                "Use either address_id or latitude/longitude, not both."
            )

        if not has_address and not has_coordinates:
            raise serializers.ValidationError(
                "Provide address_id or both latitude and longitude."
            )

        # Coordinates must be provided together
        if (latitude is None) != (longitude is None):
            raise serializers.ValidationError({
                "location": "Both latitude and longitude are required."
            })

        return attrs