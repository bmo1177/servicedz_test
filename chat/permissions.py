"""
chat/permissions.py
Smart Local Platform — Groupe 5
Permissions spécifiques à la messagerie
"""

from rest_framework.permissions import BasePermission
from commandes.models import Commande
from .models import Message, Conversation, Notification

class IsMessageOwner(BasePermission):
    """
    Seul l'expéditeur du message peut le modifier ou le supprimer.
    """
    def has_object_permission(self, request, view, obj):
        if not getattr(obj, "expediteur", None):
            return False
        return obj.expediteur == request.user


class IsMessageDestinataire(BasePermission):
    """
    Seul le destinataire peut marquer un message comme lu.
    """
    def has_object_permission(self, request, view, obj):
        if not getattr(obj, "destinataire", None):
            return False
        return obj.destinataire == request.user


class CanAccessCommandeChat(BasePermission):
    """
    Vérifie si l'utilisateur est soit le demandeur, soit le prestataire de la commande.
    S'applique aux Vues où `commande_id` est passé dans l'URL ou dans le payload.
    """
    def has_permission(self, request, view):
        commande_id = view.kwargs.get('commande_id') or request.data.get('commande')
        if not commande_id:
            return True # Laisse la validation aux serializers/has_object_permission

        try:
            commande = Commande.objects.get(id_commande=commande_id)
            return (
                (hasattr(request.user, 'demandeur_profil') and request.user.demandeur_profil == commande.demandeur) or
                (hasattr(commande, 'prestataire') and commande.prestataire and 
                 hasattr(request.user, 'prestataire_profil') and request.user.prestataire_profil == commande.prestataire) or 
                (request.user.role == 'customer' and commande.demandeur.utilisateur == request.user) or
                (request.user.role == 'contractor' and commande.prestataire.utilisateur == request.user)
            )
        except Commande.DoesNotExist:
            return False

    def has_object_permission(self, request, view, obj):
        # Dans le cas où obj est une Conversation ou un Message
        commande = getattr(obj, 'commande', None)
        if not commande:
            return False
        
        return (
            (request.user.role == 'customer' and commande.demandeur.utilisateur == request.user) or
            (request.user.role == 'contractor' and commande.prestataire and commande.prestataire.utilisateur == request.user)
        )


class IsConversationParticipant(BasePermission):
    """
    Vérifie que l'utilisateur participe à la conversation.
    """
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Conversation):
            return obj.participant_1 == request.user or obj.participant_2 == request.user
        return False
