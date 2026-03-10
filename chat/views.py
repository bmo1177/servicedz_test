"""
chat/views.py
Smart Local Platform — Groupe 5
Vues API pour la messagerie
"""

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from django.utils import timezone
from django.shortcuts import get_object_or_404

from .models import Message, Conversation, SignalementMessage, Notification
from .serializers import (
    MessageSerializer, 
    ConversationSerializer, 
    SignalementMessageSerializer, 
    SignalementAdminSerializer,
    NotificationSerializer
)
from .permissions import IsMessageOwner, IsMessageDestinataire, CanAccessCommandeChat, IsConversationParticipant
from accounts.permissions import IsAdminRole
from commandes.models import Commande


# ══════════════════════════════════════════════
# CONVERSATIONS
# ══════════════════════════════════════════════

class ConversationListView(generics.ListAPIView):
    """
    Liste toutes les conversations actives de l'utilisateur connecté.
    """
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Conversation.objects.filter(
            Q(participant_1=user) | Q(participant_2=user)
        ).order_by('-dernier_message_date')


class ConversationDetailView(generics.RetrieveAPIView):
    """
    Récupère le détail d'une conversation par ID de commande.
    """
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated, IsConversationParticipant]
    lookup_field = 'commande_id'

    def get_queryset(self):
        return Conversation.objects.all()

    def get_object(self):
        # On surpasse get_object pour vérifier la participation
        commande_id = self.kwargs.get('commande_id')
        user = self.request.user
        conv = get_object_or_404(
            Conversation, 
            commande__id_commande=commande_id,
            participant_1=user
        ) if Conversation.objects.filter(commande__id_commande=commande_id, participant_1=user).exists() else get_object_or_404(
            Conversation, 
            commande__id_commande=commande_id,
            participant_2=user
        )
        self.check_object_permissions(self.request, conv)
        return conv


# ══════════════════════════════════════════════
# MESSAGES
# ══════════════════════════════════════════════

class MessageHistoryView(generics.ListAPIView):
    """
    Renvoie l'historique de tous les messages pour une commande.
    """
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated, CanAccessCommandeChat]

    def get_queryset(self):
        commande_id = self.kwargs.get('commande_id')
        return Message.objects.filter(commande__id_commande=commande_id).order_by('date_envoi')


class MessageCreateView(generics.CreateAPIView):
    """
    Envoie un nouveau message.
    """
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated, CanAccessCommandeChat]


class MessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Gérer un message spécifique (récupération, modification, et suppression logique).
    """
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated, IsMessageOwner]

    def perform_destroy(self, instance):
        # Soft delete
        instance.est_supprime = True
        instance.contenu = "Ce message a été supprimé."
        instance.piece_jointe_url = None
        instance.save()


class MessageReadView(APIView):
    """
    Marquer un message spécifique comme lu.
    """
    permission_classes = [permissions.IsAuthenticated, IsMessageDestinataire]

    def put(self, request, pk):
        try:
            msg = Message.objects.get(pk=pk)
            self.check_object_permissions(request, msg)
            if not msg.est_lu:
                msg.est_lu = True
                msg.date_lecture = timezone.now()
                msg.save()
            return Response({"detail": "Message marqué comme lu."})
        except Message.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)


class MessageReadAllView(APIView):
    """
    Marquer tous les messages d'une commande comme lus pour l'utilisateur.
    """
    permission_classes = [permissions.IsAuthenticated, CanAccessCommandeChat]

    def put(self, request, commande_id):
        user = request.user
        messages = Message.objects.filter(
            commande__id_commande=commande_id,
            destinataire=user,
            est_lu=False
        )
        count = messages.update(est_lu=True, date_lecture=timezone.now())
        
        # Mettre à jour la conversation
        if count > 0:
            try:
                conv = Conversation.objects.get(commande__id_commande=commande_id)
                conv.non_lu_compteur = 0 # simplisation, ça remet à zéro
                conv.save()
            except Conversation.DoesNotExist:
                pass

        return Response({"detail": f"{count} messages marqués comme lus."})


# ══════════════════════════════════════════════
# NOTIFICATIONS
# ══════════════════════════════════════════════

class NotificationListView(generics.ListAPIView):
    """
    Lister les notifications de l'utilisateur.
    """
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(utilisateur=self.request.user).order_by('-created_at')


class NotificationReadView(APIView):
    """
    Marquer une notification comme lue.
    """
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request, pk):
        try:
            notif = Notification.objects.get(pk=pk, utilisateur=request.user)
            notif.est_lue = True
            notif.save()
            return Response({"detail": "Notification marquée lue."})
        except Notification.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)


class NotificationReadAllView(APIView):
    """
    Marquer toutes les notifications comme lues.
    """
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request):
        Notification.objects.filter(utilisateur=request.user, est_lue=False).update(est_lue=True)
        return Response({"detail": "Toutes les notifications sont lues."})


# ══════════════════════════════════════════════
# SIGNALEMENTS & MODERATION
# ══════════════════════════════════════════════

class MessageSignalerView(generics.CreateAPIView):
    """
    Signaler un message inapproprié.
    """
    serializer_class = SignalementMessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        message = get_object_or_404(Message, id_message=self.kwargs.get('pk'))
        serializer.save(message=message, signaleur=self.request.user)


class AdminSignalementListView(generics.ListAPIView):
    """
    Liste tous les signalements (Admin uniquement).
    """
    queryset = SignalementMessage.objects.all()
    serializer_class = SignalementAdminSerializer
    permission_classes = [IsAdminRole]


class AdminSignalementDetailView(generics.RetrieveUpdateAPIView):
    """
    Traiter un signalement (Admin uniquement).
    """
    queryset = SignalementMessage.objects.all()
    serializer_class = SignalementAdminSerializer
    permission_classes = [IsAdminRole]
