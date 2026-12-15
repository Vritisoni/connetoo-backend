from django.urls import path

from .views import (
    MyAvailabilityView,
    MyWorkingHoursView,
    WorkingHoursDetailView
)


urlpatterns = [

    path(
        "me/",
        MyAvailabilityView.as_view(),
        name="my-availability"
    ),

    path(
        "working-hours/",
        MyWorkingHoursView.as_view(),
        name="my-working-hours"
    ),

    path(
        "working-hours/<int:pk>/",
        WorkingHoursDetailView.as_view(),
        name="working-hours-detail"
    ),

]