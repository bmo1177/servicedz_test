"""
prestataires/urls_admin.py
Smart Local Platform — Groupe 2
Endpoints admin pour la gestion des prestataires
"""

from django.urls import path
from .views import AdminPrestaireListView, AdminPrestataireVerifyView

urlpatterns = [
    path('', AdminPrestaireListView.as_view(), name='admin-prestataire-list'),
    path('<uuid:id_prestataire>/verify/', AdminPrestataireVerifyView.as_view(), name='admin-prestataire-verify'),
]
