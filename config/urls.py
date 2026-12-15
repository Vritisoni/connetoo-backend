"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # Swagger Schema
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),

    # Swagger UI
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),

    # Authentication
    path("api/v1/auth/", include("apps.accounts.urls")),

    # Categories
    path("api/v1/categories/", include("apps.categories.urls")),

    # Seller Services
    path("api/v1/services/", include("apps.seller_services.urls")),

    # KYC
    path("api/v1/kyc/", include("apps.kyc.urls")),

    #avalibility
    path(
    "api/v1/availability/",
    include("apps.availability.urls")),

    #locaion
    path(
    "api/v1/locations/",
    include("apps.locations.urls")),

    path("api/v1/search/", include("apps.discovery.urls")),

]
