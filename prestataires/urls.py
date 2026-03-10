"""
prestataires/urls.py
Smart Local Platform — Groupe 2
Endpoints prestataire et admin
"""

from django.urls import path
from .views import (
    CategorieServiceListView,
    PrestataireRegisterView,
    PrestataireMeView,
    ServiceOffreListCreateView,
    ServiceOffreDetailView,
    DisponibiliteListView,
    DisponibiliteSetView,
    DocumentPrestataireListCreateView,
    VerificationStatusView,
    AdminPrestaireListView,
    AdminPrestataireVerifyView,
)

urlpatterns = [
    # Catégories (public)
    path('categories/', CategorieServiceListView.as_view(), name='categories-list'),

    # Prestataire — profil
    path('register/', PrestataireRegisterView.as_view(), name='prestataire-register'),
    path('me/', PrestataireMeView.as_view(), name='prestataire-me'),

    # Services CRUD
    path('services/', ServiceOffreListCreateView.as_view(), name='service-list-create'),
    path('services/<uuid:id_offre>/', ServiceOffreDetailView.as_view(), name='service-detail'),

    # Disponibilité
    path('availability/', DisponibiliteListView.as_view(), name='availability-list'),
    path('availability/set/', DisponibiliteSetView.as_view(), name='availability-set'),

    # Documents
    path('documents/', DocumentPrestataireListCreateView.as_view(), name='document-list-create'),

    # Vérification
    path('verif-status/', VerificationStatusView.as_view(), name='verif-status'),
]

# URLs admin (incluses séparément dans config/urls.py)
admin_urlpatterns = [
    path('', AdminPrestaireListView.as_view(), name='admin-prestataire-list'),
    path('<uuid:id_prestataire>/verify/', AdminPrestataireVerifyView.as_view(), name='admin-prestataire-verify'),
]
