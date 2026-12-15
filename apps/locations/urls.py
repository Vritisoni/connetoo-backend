from django.urls import path

from .views import (
    CustomerAddressListCreateView,
    CustomerAddressDetailView,
    SellerLocationView,
)

urlpatterns = [
    # Customer addresses
    path(
        "addresses/",
        CustomerAddressListCreateView.as_view(),
        name="customer-address-list-create"
    ),
    path(
        "addresses/<int:pk>/",
        CustomerAddressDetailView.as_view(),
        name="customer-address-detail"
    ),

    # Seller location
    path(
        "seller/",
        SellerLocationView.as_view(),
        name="seller-location"
    ),
]