from rest_framework import serializers

from .models import SellerAvailability, SellerWorkingHours


class SellerAvailabilitySerializer(serializers.ModelSerializer):

    class Meta:
        model = SellerAvailability

        fields = [
            "is_available",
            "updated_at",
        ]

        read_only_fields = ["updated_at"]


class SellerWorkingHoursSerializer(serializers.ModelSerializer):

    day_name = serializers.CharField(
        source="get_day_of_week_display",
        read_only=True
    )

    class Meta:
        model = SellerWorkingHours

        fields = [
            "id",
            "day_of_week",
            "day_name",
            "start_time",
            "end_time",
            "break_start",
            "break_end",
            "is_working_day",
        ]

        read_only_fields = ["id", "day_name"]

    def validate(self, attrs):

        instance = self.instance

        working = attrs.get(
            "is_working_day",
            instance.is_working_day if instance else True
        )

        start = attrs.get(
            "start_time",
            instance.start_time if instance else None
        )

        end = attrs.get(
            "end_time",
            instance.end_time if instance else None
        )

        break_start = attrs.get(
            "break_start",
            instance.break_start if instance else None
        )

        break_end = attrs.get(
            "break_end",
            instance.break_end if instance else None
        )

        if working:

            if not start or not end or start >= end:
                raise serializers.ValidationError({
                    "working_hours": "Valid start and end times are required."
                })

            if (break_start is None) != (break_end is None):
                raise serializers.ValidationError({
                    "break_time": "Both break start and end are required."
                })

            if break_start and break_end:
                if not (start <= break_start < break_end <= end):
                    raise serializers.ValidationError({
                        "break_time": "Break must be within working hours."
                    })

        else:
            # Off day par working aur break timings ki zarurat nahi.
            attrs["start_time"] = None
            attrs["end_time"] = None
            attrs["break_start"] = None
            attrs["break_end"] = None

        day = attrs.get(
            "day_of_week",
            instance.day_of_week if instance else None
        )

        if day is not None:

            if instance:
                seller = instance.seller
            else:
                seller = getattr(
                    self.context["request"].user,
                    "seller_profile",
                    None
                )

            if seller is None:
                raise serializers.ValidationError(
                    "Seller profile not found."
                )

            queryset = SellerWorkingHours.objects.filter(
                seller=seller,
                day_of_week=day
            )

            if instance:
                queryset = queryset.exclude(pk=instance.pk)

            if queryset.exists():
                raise serializers.ValidationError({
                    "day_of_week": "Schedule already exists for this day."
                })

        return attrs