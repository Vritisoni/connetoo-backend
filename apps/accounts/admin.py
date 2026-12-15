from django.contrib import admin

# Register your models here.

from django.contrib.auth.admin import UserAdmin
from .models import User, CustomerProfile, SellerProfile, OTP


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    ordering = ("phone",)

    list_display = (
        "phone",
        "role",
        "is_active",
        "is_staff",
    )

    fieldsets = (
        (None, {"fields": ("phone", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name", "email")}),
        ("Permissions", {
            "fields": (
                "role",
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("phone", "password1", "password2", "role"),
        }),
    )

    search_fields = ("phone",)


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "created_at")
    search_fields = ("user__phone", "full_name")


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "business_name", "approval_status", "is_available")
    list_filter = ("approval_status", "is_available")
    search_fields = ("user__phone", "business_name")


@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ("phone", "purpose", "expires_at", "attempts", "is_verified")
    search_fields = ("phone",)