from django.urls import path

from .views import NearbySellerSearchView


urlpatterns = [
    path(
        "sellers/",
        NearbySellerSearchView.as_view(),
        name="nearby-seller-search"
    ),
]