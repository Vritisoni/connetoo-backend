from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.hashers import check_password
from django.db import transaction
from django.utils import timezone
from datetime import timedelta
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
import secrets
from rest_framework.exceptions import (
    AuthenticationFailed,
    Throttled,
    ValidationError,
)
from rest_framework.exceptions import APIException
from rest_framework_simplejwt.tokens import RefreshToken

from .models import OTP

User = get_user_model()


class OTPRateLimitError(APIException):
    status_code = 429
    default_detail = "Please wait before requesting another OTP."
    default_code = "otp_rate_limit"


class OTPDeliveryError(APIException):
    status_code = 502
    default_detail = "Unable to send OTP. Please try again."
    default_code = "otp_delivery_failed"


def send_sms(phone, otp_code):

    account_sid = settings.TWILIO_ACCOUNT_SID
    auth_token = settings.TWILIO_AUTH_TOKEN

    from_number = settings.TWILIO_FROM_NUMBER
    messaging_service_sid = (
        settings.TWILIO_MESSAGING_SERVICE_SID
    )

    if not account_sid or not auth_token:
        raise OTPDeliveryError(
            "Twilio credentials are not configured."
        )

    if not messaging_service_sid and not from_number:
        raise OTPDeliveryError(
            "Twilio sender number or messaging service is required."
        )

    client = Client(account_sid, auth_token)

    message_data = {
        "to": phone,
        "body": f"Your Home Services verification OTP is {otp_code}. "
                f"It is valid for 5 minutes."
    }

    if messaging_service_sid:
        message_data["messaging_service_sid"] = messaging_service_sid
    else:
        message_data["from_"] = from_number

    try:
        client.messages.create(**message_data)

    except TwilioRestException:
        raise OTPDeliveryError()

    except Exception:
        raise OTPDeliveryError()


def generate_otp(phone):

    now = timezone.now()

    recent_otp = OTP.objects.filter(
        phone=phone,
        purpose=OTP.Purpose.LOGIN,
        created_at__gte=now - timedelta(
            seconds=settings.OTP_RESEND_INTERVAL
        )
    ).exists()

    if recent_otp:
        raise OTPRateLimitError()

    # Generate six digit OTP
    otp_code = str(
        secrets.randbelow(900000) + 100000
    )

    # Save hashed OTP in database
    otp = OTP.objects.create(
        phone=phone,
        otp_hash=make_password(otp_code),
        purpose=OTP.Purpose.LOGIN,
        expires_at=now + timedelta(
            seconds=settings.OTP_TTL
        )
    )

    try:
        if settings.OTP_SENDER == "twilio":
            send_sms(phone, otp_code)

        elif settings.OTP_SENDER == "console":
            print(f"Development OTP for {phone}: {otp_code}")

        else:
            raise OTPDeliveryError(
                "Invalid OTP sender configuration."
            )

    except Exception:
        otp.delete()
        raise

    return True

def verify_otp(phone, otp_code):
    result = None

    with transaction.atomic():
        otp = (
            OTP.objects
            .select_for_update()
            .filter(
                phone=phone,
                purpose=OTP.Purpose.LOGIN,
                is_verified=False,
            )
            .order_by("-created_at")
            .first()
        )

        if not otp:
            result = "invalid"

        elif otp.expires_at <= timezone.now():
            otp.is_verified = True
            otp.save(update_fields=["is_verified"])
            result = "expired"

        elif otp.attempts >= settings.OTP_MAX_ATTEMPTS:
            otp.is_verified = True
            otp.save(update_fields=["is_verified"])
            result = "max_attempts"

        elif not check_password(otp_code, otp.otp_hash):
            otp.attempts += 1

            if otp.attempts >= settings.OTP_MAX_ATTEMPTS:
                otp.is_verified = True

            otp.save(update_fields=["attempts", "is_verified"])

            result = (
                "max_attempts"
                if otp.attempts >= settings.OTP_MAX_ATTEMPTS
                else "wrong"
            )

        else:
            otp.is_verified = True
            otp.save(update_fields=["is_verified"])

            user, is_new_user = User.objects.get_or_create(
                phone=phone
            )

            refresh = RefreshToken.for_user(user)
            refresh["role"] = user.role

            result = {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "role": user.role,
                "is_new_user": is_new_user,
            }

        if result == "invalid":
            raise AuthenticationFailed("Invalid OTP.")

        if result == "expired":
            raise ValidationError("OTP has expired. Please request a new OTP.")

        if result == "wrong":
            raise AuthenticationFailed("Incorrect OTP.")

        if result == "max_attempts":
            raise Throttled(
                detail="Maximum OTP attempts reached. Request a new OTP."
            )

        return result