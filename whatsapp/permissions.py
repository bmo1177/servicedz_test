from rest_framework import permissions

class CanManageWhatsApp(permissions.BasePermission):
    """Only admins can send bulk WhatsApp messages"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and getattr(request.user, 'role', '') == 'admin'

class CanManageOwnPreferences(permissions.BasePermission):
    """Users can only manage their own WhatsApp preferences"""
    def has_object_permission(self, request, view, obj):
        return obj.id_utilisateur == request.user
