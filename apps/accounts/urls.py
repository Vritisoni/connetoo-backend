from django.urls import path
from .views import SendOTPView, VerifyOTPView
from .views import CustomerProfileView
from .views import SellerProfileView

from .views import (
    
    CustomTokenRefreshView,
    LogoutView,
    DeactivateAccountView,
)

urlpatterns = [
    path("send-otp/", SendOTPView.as_view(), name="send-otp"),
    path("verify-otp/", VerifyOTPView.as_view(), name="verify-otp"),
    path("me/profile/", CustomerProfileView.as_view(), name="customer-profile"),
    path("seller/profile/", SellerProfileView.as_view(), name="seller-profile"),
    # path(
    # "me/seller-profile/",
    # SellerProfileView.as_view(),
    # name="seller-profile",
    # ),
    # JWT Refresh
    path(
        "token/refresh/",
        CustomTokenRefreshView.as_view(),
        name="token-refresh"
    ),

    # Logout
    path(
        "logout/",
        LogoutView.as_view(),
        name="logout"
    ),

    # Deactivate Account
    path(
        "deactivate/",
        DeactivateAccountView.as_view(),
        name="deactivate-account"
    ),


]

