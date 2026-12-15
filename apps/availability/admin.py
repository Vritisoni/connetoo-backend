from django.contrib import admin
from .models import SellerAvailability, SellerWorkingHours


@admin.register(SellerAvailability)
class SellerAvailabilityAdmin(admin.ModelAdmin):
    list_display = ("id", "seller", "is_available", "updated_at")
    list_filter = ("is_available",)
    search_fields = ("seller__full_name", "seller__user__email")


@admin.register(SellerWorkingHours)
class SellerWorkingHoursAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "seller",
        "day_of_week",
        "is_working_day",
        "start_time",
        "end_time",
    )
    list_filter = ("day_of_week", "is_working_day")
    search_fields = ("seller__full_name",)
    ordering = ("seller", "day_of_week")