from django.urls import path
from .views import MyKYCView, AdminKYCListView, AdminKYCReviewView

urlpatterns = [
    path("my-kyc/", MyKYCView.as_view(), name="my-kyc"),
    path("admin/list/", AdminKYCListView.as_view(), name="admin-kyc-list"),
    path("admin/<int:pk>/review/", AdminKYCReviewView.as_view(), name="admin-kyc-review"),
]