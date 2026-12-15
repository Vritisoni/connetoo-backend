from django.db import models


class SellerAvailability(models.Model):

    seller = models.OneToOneField(
        "accounts.SellerProfile",
        on_delete=models.CASCADE,
        related_name="availability"
    )

    is_available = models.BooleanField(default=False)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "seller_availability"

    def __str__(self):
        return f"{self.seller.full_name} - {'Available' if self.is_available else 'Unavailable'}"


class SellerWorkingHours(models.Model):

    class WeekDay(models.IntegerChoices):
        MONDAY = 0, "Monday"
        TUESDAY = 1, "Tuesday"
        WEDNESDAY = 2, "Wednesday"
        THURSDAY = 3, "Thursday"
        FRIDAY = 4, "Friday"
        SATURDAY = 5, "Saturday"
        SUNDAY = 6, "Sunday"

    seller = models.ForeignKey(
        "accounts.SellerProfile",
        on_delete=models.CASCADE,
        related_name="working_hours"
    )

    day_of_week = models.IntegerField(choices=WeekDay.choices)

    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)

    break_start = models.TimeField(null=True, blank=True)
    break_end = models.TimeField(null=True, blank=True)

    is_working_day = models.BooleanField(default=True)

    class Meta:
        db_table = "seller_working_hours"
        ordering = ["day_of_week"]

        constraints = [
            models.UniqueConstraint(
                fields=["seller", "day_of_week"],
                name="unique_seller_working_day"
            )
        ]

    def __str__(self):
        return f"{self.seller.full_name} - {self.get_day_of_week_display()}"