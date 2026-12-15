from django.urls import path

from .views import (
    CategoryListCreateView,
    CategoryDetailView,
    CategorySubcategoryListView,
    CityCategoryListCreateView,
    CityCategoryDetailView,
)

urlpatterns = [

    # Category APIs
    path(
        "",
        CategoryListCreateView.as_view(),
        name="category-list-create"
    ),

    path(
        "<int:pk>/",
        CategoryDetailView.as_view(),
        name="category-detail"
    ),

    path(
        "<int:category_id>/subcategories/",
        CategorySubcategoryListView.as_view(),
        name="category-subcategories"
    ),

    # City Category APIs
    path(
        "city-mapping/",
        CityCategoryListCreateView.as_view(),
        name="city-category-list-create"
    ),

    path(
        "city-mapping/<int:pk>/",
        CityCategoryDetailView.as_view(),
        name="city-category-detail"
    ),
]