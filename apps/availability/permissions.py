from rest_framework.permissions import BasePermission


class IsSeller(BasePermission):

    message = "Only sellers can access this resource."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, "seller_profile")
        )