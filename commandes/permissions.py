"""
commandes/permissions.py
Smart Local Platform — Groupe 4
Permissions DRF pour le module Avis & Feedback.
"""

from rest_framework.permissions import BasePermission
from django.utils import timezone
from datetime import timedelta


class IsReviewOwner(BasePermission):
    """Autorise uniquement l'auteur de l'avis à le modifier/supprimer."""
    message = "Vous ne pouvez modifier que vos propres avis."

    def has_object_permission(self, request, view, obj):
        return obj.id_auteur == request.user


class CanEditReview(BasePermission):
    """Autorise la modification d'un avis uniquement dans les 7 jours suivant sa création."""
    message = "La modification n'est possible que dans les 7 jours suivant la création de l'avis."

    def has_object_permission(self, request, view, obj):
        return obj.created_at >= (timezone.now() - timedelta(days=7))


class CanRespondToReview(BasePermission):
    """
    Autorise uniquement le prestataire qui a exécuté la commande
    associée à l'avis à y répondre.
    """
    message = "Seul le prestataire ayant exécuté cette commande peut répondre à cet avis."

    def has_object_permission(self, request, view, obj):
        # obj is an Avis instance
        if not obj.commande.prestataire:
            return False
        return obj.commande.prestataire.utilisateur == request.user
