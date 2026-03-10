"""
chat/models.py
Smart Local Platform — Groupe 5
Modèles: Message, Conversation, SignalementMessage, Notification
"""

import uuid
from django.db import models
from django.conf import settings
from commandes.models import Commande

# ══════════════════════════════════════════════
# MESSAGE (Chat interne)
# ══════════════════════════════════════════════

class Message(models.Model):
    """
    Message de chat entre deux utilisateurs pour une commande spécifique.
    """
    class TypeMessageChoices(models.TextChoices):
        TEXT = 'text', 'Texte'
        IMAGE = 'image', 'Image'
        FILE = 'file', 'Fichier'

    id_message = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    commande = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name='messages',
        db_column='id_commande',
    )
    expediteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages_envoyes',
        db_column='id_expediteur',
    )
    destinataire = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages_recus',
        db_column='id_destinataire',
    )
    contenu = models.TextField()
    type_message = models.CharField(
        max_length=20,
        choices=TypeMessageChoices.choices,
        default=TypeMessageChoices.TEXT,
    )
    piece_jointe_url = models.CharField(max_length=500, blank=True, null=True)
    est_lu = models.BooleanField(default=False)
    date_envoi = models.DateTimeField(auto_now_add=True)
    date_lecture = models.DateTimeField(null=True, blank=True)
    est_supprime = models.BooleanField(default=False)

    class Meta:
        db_table = 'message'
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
        ordering = ['date_envoi']

    def __str__(self):
        return f"Msg {self.id_message} ({self.expediteur} -> {self.destinataire})"


# ══════════════════════════════════════════════
# CONVERSATION (Cache des chats par commande)
# ══════════════════════════════════════════════

class Conversation(models.Model):
    """
    Instance de conversation rattachée à une commande pour lister rapidement
    les chats actifs avec leur statut de lecteur et dernier message.
    """
    id_conversation = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    commande = models.OneToOneField(
        Commande,
        on_delete=models.CASCADE,
        related_name='conversation',
        db_column='id_commande',
    )
    participant_1 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversations_p1',
        db_column='id_participant_1',
    )
    participant_2 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversations_p2',
        db_column='id_participant_2',
    )
    dernier_message_id = models.UUIDField(null=True, blank=True)
    dernier_message_date = models.DateTimeField(auto_now_add=True)
    non_lu_compteur = models.IntegerField(default=0)

    class Meta:
        db_table = 'conversation'
        verbose_name = 'Conversation'
        verbose_name_plural = 'Conversations'

    def __str__(self):
        return f"Conv commande {self.commande.titre}"


# ══════════════════════════════════════════════
# SIGNALEMENT MESSAGE (Modération)
# ══════════════════════════════════════════════

class SignalementMessage(models.Model):
    """
    Signalement d'un message inapproprié (modération).
    """
    class MotifChoices(models.TextChoices):
        SPAM = 'spam', 'Spam'
        HARCELEMENT = 'harcelement', 'Harcèlement'
        INAPPROPRIE = 'inapproprie', 'Contenu inapproprié'

    class StatutChoices(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        TRAITE = 'traite', 'Traité'
        REJETE = 'rejete', 'Rejeté'

    id_signalement = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name='signalements',
        db_column='id_message',
    )
    signaleur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='messages_signales',
        db_column='id_signaleur',
    )
    motif = models.CharField(
        max_length=50,
        choices=MotifChoices.choices,
    )
    statut = models.CharField(
        max_length=50,
        choices=StatutChoices.choices,
        default=StatutChoices.EN_ATTENTE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'signalement_message'
        verbose_name = 'Signalement de message'
        verbose_name_plural = 'Signalements de messages'
        ordering = ['-created_at']

    def __str__(self):
        return f"Signalement {self.get_motif_display()} sur Msg {self.message.id_message}"


# ══════════════════════════════════════════════
# NOTIFICATION (Push backend)
# ══════════════════════════════════════════════

class Notification(models.Model):
    """
    Notification pour le chat (nouveau message, etc.).
    """
    class TypeNotificationChoices(models.TextChoices):
        NOUVEAU_MESSAGE = 'nouveau_message', 'Nouveau message'
        MESSAGE_LU = 'message_lu', 'Message lu'

    id_notification = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications',
        db_column='id_utilisateur',
    )
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name='notifications_liees',
        db_column='id_message',
    )
    type_notification = models.CharField(
        max_length=50,
        choices=TypeNotificationChoices.choices,
        default=TypeNotificationChoices.NOUVEAU_MESSAGE,
    )
    est_lue = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notification'
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
        ordering = ['-created_at']

    def __str__(self):
        return f"Notif {self.get_type_notification_display()} pour {self.utilisateur}"
