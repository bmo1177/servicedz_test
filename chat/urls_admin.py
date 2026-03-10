"""
chat/urls_admin.py
Smart Local Platform — Groupe 5
Routes pour l'API Messagerie — Administration
"""

from django.urls import path
from .views import (
    AdminSignalementListView,
    AdminSignalementDetailView
)

urlpatterns = [
    path('signalements/', AdminSignalementListView.as_view(), name='admin-signalement-list'),
    path('signalements/<uuid:pk>/', AdminSignalementDetailView.as_view(), name='admin-signalement-detail'),
]
