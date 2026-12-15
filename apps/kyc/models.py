from django.db import models

from django.db import models
from django.conf import settings


class SellerKYC(models.Model):

    class DocumentType(models.TextChoices):
        AADHAAR = "aadhaar", "Aadhaar"
        PAN = "pan", "PAN Card"
        PASSPORT = "passport", "Passport"
        DRIVING_LICENSE = "driving_license", "Driving License"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    seller = models.OneToOneField(
        "accounts.SellerProfile",
        on_delete=models.CASCADE,
        related_name="kyc"
    )

    document_type = models.CharField(
        max_length=30,
        choices=DocumentType.choices
    )

    document_number_last4 = models.CharField(max_length=4)

    document_file = models.FileField(
        upload_to="kyc/documents/"
    )

    selfie_file = models.FileField(
        upload_to="kyc/selfies/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    admin_remarks = models.TextField(blank=True)

    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"KYC - {self.seller.full_name} ({self.status})"