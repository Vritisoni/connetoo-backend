from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema
from .serializers import VerifyOTPSerializer
from .services import verify_otp
from .serializers import SendOTPSerializer
from .services import generate_otp
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from .models import CustomerProfile
from .serializers import CustomerProfileSerializer
from .models import SellerProfile
from .serializers import SellerProfileSerializer
from django.db import transaction
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.token_blacklist.models import (
    OutstandingToken,
    BlacklistedToken,
)

from .models import CustomerProfile
from .serializers import CustomerProfileSerializer



class SendOTPView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=SendOTPSerializer,
        responses={200: None},
        description="Generate and send OTP to the customer's phone number."
    )
    def post(self, request):

        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        phone = serializer.validated_data["phone"]

        generate_otp(phone)

        return Response(
            {
                "success": True,
                "message": "OTP generated successfully. Check development terminal."
            },
            status=status.HTTP_200_OK
        )





class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=VerifyOTPSerializer,
        description="Verify OTP and login or register the user.",
    )
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = verify_otp(
            phone=serializer.validated_data["phone"],
            otp_code=serializer.validated_data["otp"],
        )

        return Response(
            {
                "success": True,
                "message": "Login successful.",
                "access": result["access"],
                "refresh": result["refresh"],
                "role": result["role"],
                "is_new_user": result["is_new_user"],
            },
            status=status.HTTP_200_OK,
        )




class CustomerProfileView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        responses=CustomerProfileSerializer,
        description="Get the logged-in customer's profile.",
    )
    def get(self, request):
        profile, created = CustomerProfile.objects.get_or_create(
            user=request.user
        )

        serializer = CustomerProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        request=CustomerProfileSerializer,
        responses=CustomerProfileSerializer,
        description="Update the logged-in customer's profile.",
    )
    def patch(self, request):
        profile, created = CustomerProfile.objects.get_or_create(
            user=request.user
        )

        serializer = CustomerProfileSerializer(
            profile,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)



class SellerProfileView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        responses=SellerProfileSerializer,
        description="Get the logged-in user's seller profile.",
    )
    def get(self, request):
        profile, created = SellerProfile.objects.get_or_create(
            user=request.user
        )

        serializer = SellerProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        request=SellerProfileSerializer,
        responses=SellerProfileSerializer,
        description="Create or update the logged-in user's seller profile.",
    )
    def patch(self, request):
        profile, created = SellerProfile.objects.get_or_create(
            user=request.user
        )

        serializer = SellerProfileSerializer(
            profile,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)







# --------------------------------
# REFRESH JWT TOKEN
# --------------------------------

class CustomTokenRefreshView(TokenRefreshView):

    permission_classes = []

    def post(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(
            {
                "success": True,
                "message": "Token refreshed successfully",
                "data": serializer.validated_data
            },
            status=status.HTTP_200_OK
        )


# --------------------------------
# LOGOUT
# --------------------------------

class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        refresh_token = request.data.get("refresh")

        if not refresh_token:
            return Response(
                {
                    "success": False,
                    "message": "Refresh token is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            token = RefreshToken(refresh_token)

            # Ensure token belongs to logged-in user
            if str(token["user_id"]) != str(request.user.id):
                return Response(
                    {
                        "success": False,
                        "message": "Token does not belong to this user"
                    },
                    status=status.HTTP_403_FORBIDDEN
                )

            token.blacklist()

            return Response(
                {
                    "success": True,
                    "message": "Logged out successfully"
                },
                status=status.HTTP_200_OK
            )

        except TokenError:

            return Response(
                {
                    "success": False,
                    "message": "Invalid or expired refresh token"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


# --------------------------------
# DEACTIVATE ACCOUNT
# --------------------------------

class DeactivateAccountView(APIView):

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):

        user = request.user

        # Deactivate account
        user.is_active = False
        user.save(update_fields=["is_active"])

        # Blacklist all outstanding refresh tokens
        outstanding_tokens = OutstandingToken.objects.filter(
            user=user
        )

        for token in outstanding_tokens:

            BlacklistedToken.objects.get_or_create(
                token=token
            )

        return Response(
            {
                "success": True,
                "message": "Account deactivated successfully"
            },
            status=status.HTTP_200_OK
        )