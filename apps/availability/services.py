from django.utils import timezone
from django.utils import timezone
from .models import SellerAvailability, SellerWorkingHours

def is_seller_available(seller, at=None):
    """
    Check whether a seller can receive a booking request.

    Conditions:
    1. Seller availability toggle must be ON.
    2. Today must be a working day.
    3. Current time must be within working hours.
    4. Current time must not be within break time.
    """

    if at is None:
        at = timezone.localtime()

    local_time = timezone.localtime(at)
    current_day = local_time.weekday()
    current_time = local_time.time()

    # Check seller's availability toggle
    try:
        availability = seller.availability
    except SellerAvailability.DoesNotExist:
        return False

    if not availability.is_available:
        return False

    # Check today's working schedule
    schedule = SellerWorkingHours.objects.filter(
        seller=seller,
        day_of_week=current_day,
        is_working_day=True
    ).first()

    if schedule is None:
        return False

    # Check working hours
    if not (schedule.start_time <= current_time < schedule.end_time):
        return False

    # Check break time
    if schedule.break_start and schedule.break_end:
        if schedule.break_start <= current_time < schedule.break_end:
            return False

    return True


from .models import SellerAvailability, SellerWorkingHours