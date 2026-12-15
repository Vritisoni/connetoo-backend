from django.contrib import admin
from .models import Category, CityCategory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "slug",
        "parent",
        "is_active",
        "sort_order",
    )

    list_filter = (
        "is_active",
        "parent",
    )

    search_fields = (
        "name",
        "slug",
    )

    ordering = ("sort_order", "name")


@admin.register(CityCategory)
class CityCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "category",
        "city",
        "is_active",
        "created_at",
    )

    list_filter = (
        "city",
        "is_active",
    )

    search_fields = (
        "category__name",
        "city",
    )

# 2. Agar koi aur simple model ho toh use aise register kar sakte hain:
# from .models import Product
# admin.site.register(Product)