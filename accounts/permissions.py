"""
accounts/permissions.py
Smart Local Platform — Groupe 1
Permissions DRF personnalisées basées sur les rôles (ENUM) pour utilisation par tous les groupes.
"""

from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    """Autorise uniquement les utilisateurs ayant le rôle 'admin'."""
    message = "Accès réservé aux administrateurs."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'admin'
        )


class IsContractor(BasePermission):
    """Autorise uniquement les utilisateurs ayant le rôle 'contractor' (prestataire)."""
    message = "Accès réservé aux prestataires."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'contractor'
        )


class IsCustomer(BasePermission):
    """Autorise uniquement les utilisateurs ayant le rôle 'customer' (demandeur)."""
    message = "Accès réservé aux demandeurs."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'customer'
        )


class IsContractorOrAdmin(BasePermission):
    """Autorise les prestataires et les administrateurs."""
    message = "Accès réservé aux prestataires et administrateurs."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in ('contractor', 'admin')
        )


class HasModulePermission(BasePermission):
    """
    Vérifie si l'utilisateur possède une permission spécifique
    via le système natif de Django (PermissionsMixin).

    Utilisation dans une vue :
        permission_classes = [HasModulePermission]
        required_permission = 'accounts.add_utilisateur'
    """
    message = "Vous n'avez pas la permission requise."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        required_perm = getattr(view, 'required_permission', None)
        if required_perm is None:
            return False

        return request.user.has_perm(required_perm)
