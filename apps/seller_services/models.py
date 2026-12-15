from django.db import models


class SellerService(models.Model):

    seller = models.ForeignKey(
        "accounts.SellerProfile",
        on_delete=models.CASCADE,
        related_name="services"
    )

    category = models.ForeignKey(
        "categories.Category",
        on_delete=models.PROTECT,
        related_name="seller_services"
    )

    name = models.CharField(max_length=150)

    description = models.TextField(
        blank=True,
        null=True
    )

    image_url = models.URLField(
        blank=True,
        null=True
    )

    duration_minutes = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "seller_services"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["seller", "category", "name"],
                name="unique_seller_category_service"
            )
        ]

    def __str__(self):
        return f"{self.name} - {self.seller}"