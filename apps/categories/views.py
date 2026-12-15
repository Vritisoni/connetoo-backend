from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

from .models import Category, CityCategory
from .serializers import CategorySerializer, CityCategorySerializer


# ----------------------------------
# CATEGORY CREATE / LIST
# ----------------------------------

class CategoryListCreateView(generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        return Category.objects.filter(
            is_active=True,
            parent__isnull=True
        ).prefetch_related("subcategories")


# ----------------------------------
# CATEGORY DETAIL / UPDATE / DELETE
# ----------------------------------



import os

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        return Category.objects.all()

    def perform_destroy(self, instance):
        # Delete category image from storage
        if instance.icon:
            if instance.icon.storage.exists(instance.icon.name):
                instance.icon.delete(save=False)

        # Permanently delete category
        instance.delete()
# ----------------------------------
# CATEGORY SUBCATEGORIES
# ----------------------------------

class CategorySubcategoryListView(generics.ListAPIView):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Category.objects.filter(
            parent_id=self.kwargs["category_id"],
            is_active=True
        )


# ----------------------------------
# CITY CATEGORY CREATE / LIST
# ----------------------------------

class CityCategoryListCreateView(generics.ListCreateAPIView):
    serializer_class = CityCategorySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = CityCategory.objects.filter(
            is_active=True,
            category__is_active=True
        ).select_related("category")

        city = self.request.query_params.get("city")
        category_id = self.request.query_params.get("category_id")

        if city:
            queryset = queryset.filter(city__iexact=city.strip())

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset


# ----------------------------------
# CITY CATEGORY DETAIL / UPDATE / DELETE
# ----------------------------------

class CityCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CityCategorySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return CityCategory.objects.select_related("category")

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=["is_active"])