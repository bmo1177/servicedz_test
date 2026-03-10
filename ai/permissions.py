from rest_framework import permissions
from accounts.permissions import IsAdminRole

class CanAccessRecommendations(permissions.BasePermission):
    """Most recommendations are public, but personalized ones require auth"""
    def has_permission(self, request, view):
        # 'for_you' and 'feedback' are typically authenticated actions, but since we map to simple view functions/classes, 
        # we'll let the view logic use this. 
        # By default, we let things be public unless specified.
        return True

class CanAccessAIStats(permissions.BasePermission):
    """Only admins can see AI system statistics"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and IsAdminRole().has_permission(request, view)
