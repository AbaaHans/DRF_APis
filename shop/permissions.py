from rest_framework.permissions import BasePermission

class IsAdminUser(BasePermission):
    """
    Custom permission to only allow admin users to access certain views.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_superuser)


class IsStaffMember(BasePermission):
    """
    Autorise l'accès si l'utilisateur est un membre de l'équipe (is_staff == True).
    """
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_staff)

class IsAdminOrStaff(BasePermission):
    """
    Autorise si l'utilisateur est admin (is_superuser) ou membre de l'équipe (is_staff).
    Utile pour autoriser l'accès aux administrateurs comme prestataires,
    tout en réservant certaines actions (ex: création) aux membres de l'équipe.
    """
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and (user.is_superuser or user.is_staff))