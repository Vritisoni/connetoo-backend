from django.db.models import (
    Exists,
    OuterRef,
    Q,
    FloatField,
)
from django.db.models.expressions import RawSQL
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.accounts.models import SellerProfile
from apps.locations.models import CustomerAddress
from apps.availability.models import (
    SellerAvailability,
    SellerWorkingHours,
)
from apps.seller_services.models import SellerService
from apps.kyc.models import SellerKYC

from .serializers import NearbySellerSearchSerializer


class NearbySellerSearchView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        # 1. Validate search parameters
        serializer = NearbySellerSearchSerializer(
            data=request.query_params
        )

        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # 2. Get customer location
        if data.get("address_id"):

            address = get_object_or_404(
                CustomerAddress,
                id=data["address_id"],
                customer=request.user
            )

            latitude = address.latitude
            longitude = address.longitude

            if latitude is None or longitude is None:
                return Response(
                    {"message": "Selected address has no coordinates."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        else:
            latitude = data["latitude"]
            longitude = data["longitude"]

        category_id = data.get("category_id")
        radius_km = data.get("radius_km", 10)

        # 3. Get current weekday and time
        current_datetime = timezone.localtime()

        current_day = current_datetime.weekday()
        current_time = current_datetime.time()

        # 4. Check approved KYC
        approved_kyc = SellerKYC.objects.filter(
            seller_id=OuterRef("pk"),
            status="approved"
        )

        # 5. Check seller availability
        available_seller = SellerAvailability.objects.filter(
            seller_id=OuterRef("pk"),
            is_available=True
        )

        # 6. Check seller working hours
        working_hours = SellerWorkingHours.objects.filter(
            seller_id=OuterRef("pk"),
            day_of_week=current_day,
            is_working_day=True,
            start_time__lte=current_time,
            end_time__gt=current_time,
        ).filter(
            Q(break_start__isnull=True)
            | Q(break_end__isnull=True)
            | ~Q(
                break_start__lte=current_time,
                break_end__gt=current_time
            )
        )

        # 7. Check active seller services
        seller_services = SellerService.objects.filter(
            seller_id=OuterRef("pk"),
            is_active=True,
            category__is_active=True
        )

        if category_id:
            seller_services = seller_services.filter(
                category_id=category_id
            )

        # 8. Build seller queryset
        queryset = SellerProfile.objects.filter(
            approval_status="approved"
        ).annotate(
            has_approved_kyc=Exists(approved_kyc),
            is_currently_available=Exists(available_seller),
            is_working_now=Exists(working_hours),
            has_matching_service=Exists(seller_services),
        ).filter(
            has_approved_kyc=True,
            is_currently_available=True,
            is_working_now=True,
            has_matching_service=True,
        )

        # 9. PostGIS distance calculation
        seller_table = SellerProfile._meta.db_table

        queryset = queryset.annotate(
            distance_m=RawSQL(
                f"""
                ST_Distance(
                    {seller_table}.location,
                    ST_SetSRID(
                        ST_MakePoint(%s, %s),
                        4326
                    )::geography
                )
                """,
                (longitude, latitude),
                output_field=FloatField()
            )
        )

        # 10. Filter by customer radius AND seller service radius
        queryset = queryset.extra(
            where=[
                f"""
                ST_DWithin(
                    {seller_table}.location,
                    ST_SetSRID(
                        ST_MakePoint(%s, %s),
                        4326
                    )::geography,
                    LEAST(%s, {seller_table}.service_radius_km * 1000)
                )
                """
            ],
            params=[
                longitude,
                latitude,
                radius_km * 1000
            ]
        )

        # 11. Nearest sellers first
        queryset = queryset.order_by("distance_m")

        # 12. Prepare response
        results = []

        for seller in queryset:

            results.append({
                "seller_id": seller.id,
                "full_name": seller.full_name,
                "business_name": seller.business_name,
                "experience_years": seller.experience_years,
                "service_radius_km": seller.service_radius_km,
                "distance_km": round(
                    seller.distance_m / 1000,
                    2
                ),
            })

        return Response({
            "count": len(results),
            "results": results
        })