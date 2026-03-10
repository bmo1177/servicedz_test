"""
chat/urls.py
Smart Local Platform — Groupe 5
Routes pour l'API Messagerie des demandeurs/prestataires
"""

from django.urls import path
from .views import (
    ConversationListView,
    ConversationDetailView,
    MessageHistoryView,
    MessageCreateView,
    MessageDetailView,
    MessageReadView,
    MessageReadAllView,
    NotificationListView,
    NotificationReadView,
    NotificationReadAllView,
    MessageSignalerView
)

urlpatterns = [
    # Conversations
    path('conversations/', ConversationListView.as_view(), name='conversation-list'),
    path('conversations/<uuid:commande_id>/', ConversationDetailView.as_view(), name='conversation-detail'),

    # Messages
    path('messages/<uuid:commande_id>/', MessageHistoryView.as_view(), name='message-history'),
    path('messages/', MessageCreateView.as_view(), name='message-create'),
    path('messages/<uuid:pk>/', MessageDetailView.as_view(), name='message-detail'),
    path('messages/<uuid:pk>/read/', MessageReadView.as_view(), name='message-read'),
    path('messages/<uuid:commande_id>/read-all/', MessageReadAllView.as_view(), name='message-read-all'),
    path('messages/<uuid:pk>/signaler/', MessageSignalerView.as_view(), name='message-signaler'),

    # Notifications
    path('notifications/', NotificationListView.as_view(), name='notification-list'),
    path('notifications/<uuid:pk>/read/', NotificationReadView.as_view(), name='notification-read'),
    path('notifications/read-all/', NotificationReadAllView.as_view(), name='notification-read-all'),
]
