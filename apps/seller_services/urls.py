from django.urls import path

from .views import (
    MySellerServicesView,
    SellerServiceDetailView,
    BrowseServicesView,
)

urlpatterns = [

    # Seller APIs
    path(
        "my-services/",
        MySellerServicesView.as_view(),
        name="my-seller-services"
    ),

    path(
        "my-services/<int:pk>/",
        SellerServiceDetailView.as_view(),
        name="seller-service-detail"
    ),

    # Customer API
    path(
        "browse/",
        BrowseServicesView.as_view(),
        name="browse-services"
    ),

]