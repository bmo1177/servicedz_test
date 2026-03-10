"""
chat/admin.py
Smart Local Platform — Groupe 5
Configuration Django Admin pour le module de Chat
"""

from django.contrib import admin
from .models import Message, Conversation, SignalementMessage, Notification

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id_message', 'commande', 'expediteur', 'destinataire', 'est_lu', 'est_supprime', 'date_envoi')
    list_filter = ('est_lu', 'est_supprime', 'type_message', 'date_envoi')
    search_fields = ('commande__id_commande', 'expediteur__email', 'destinataire__email', 'contenu')
    readonly_fields = ('id_message', 'date_envoi', 'date_lecture')


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id_conversation', 'commande', 'participant_1', 'participant_2', 'dernier_message_date', 'non_lu_compteur')
    search_fields = ('commande__id_commande', 'participant_1__email', 'participant_2__email')


@admin.register(SignalementMessage)
class SignalementMessageAdmin(admin.ModelAdmin):
    list_display = ('id_signalement', 'message', 'signaleur', 'motif', 'statut', 'created_at')
    list_filter = ('statut', 'motif', 'created_at')
    search_fields = ('signaleur__email', 'message__id_message')
    readonly_fields = ('id_signalement', 'created_at')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id_notification', 'utilisateur', 'type_notification', 'est_lue', 'created_at')
    list_filter = ('est_lue', 'type_notification', 'created_at')
    search_fields = ('utilisateur__email', 'message__id_message')
    readonly_fields = ('id_notification', 'created_at')
