from rest_framework import permissions

class IsAuthenticated(permissions.BasePermission):
    """
    Validation personnalisee (copie G1) : l'utilisateur doit etre authentifie
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)
