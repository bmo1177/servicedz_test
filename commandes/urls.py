"""
commandes/urls.py
Smart Local Platform — Groupe 3
Endpoints demandeur, commandes, favoris et recherche
"""

from django.urls import path
from .views import (
    DemandeurRegisterView,
    DemandeurMeView,
    CommandeListCreateView,
    CommandeDetailView,
    PropositionCreateView,
    AcceptPropositionView,
    CommandeStatusUpdateView,
    SearchServicesView,
    FavorisListCreateView,
    FavorisDeleteView,
    AvisCreateView,
    AvisListView,
    AvisCommandeView,
    AvisPrestataireView,
    AvisDetailView,
    ReponseAvisCreateUpdateView,
    SignalementCreateView,
    SignalementAdminListView,
    SignalementAdminProcessView,
    PrestataireStatsView,
)

urlpatterns = [
    # Demandeur — profil
    path('demandeur/register/', DemandeurRegisterView.as_view(), name='demandeur-register'),
    path('demandeur/me/', DemandeurMeView.as_view(), name='demandeur-me'),

    # Commandes CRUD
    path('commandes/', CommandeListCreateView.as_view(), name='commande-list-create'),
    path('commandes/<uuid:id_commande>/', CommandeDetailView.as_view(), name='commande-detail'),

    # Propositions
    path('commandes/<uuid:id_commande>/propositions/', PropositionCreateView.as_view(), name='proposition-create'),
    path('commandes/<uuid:id_commande>/accept-proposition/', AcceptPropositionView.as_view(), name='accept-proposition'),

    # Statut
    path('commandes/<uuid:id_commande>/status/', CommandeStatusUpdateView.as_view(), name='commande-status'),

    # Recherche
    path('search/', SearchServicesView.as_view(), name='search-services'),

    # Favoris
    path('favoris/', FavorisListCreateView.as_view(), name='favoris-list-create'),
    path('favoris/<uuid:id_favoris>/', FavorisDeleteView.as_view(), name='favoris-delete'),
    
    # ══════════════════════════════════════════════
    # GROUPE 4 : AVIS & FEEDBACK
    # ══════════════════════════════════════════════
    
    # --- Demandeurs ---
    path('avis/', AvisListView.as_view(), name='avis-list'),
    path('avis/creer/', AvisCreateView.as_view(), name='avis-create'),
    path('avis/<uuid:id_avis>/', AvisDetailView.as_view(), name='avis-detail'),
    path('avis/commande/<uuid:id_commande>/', AvisCommandeView.as_view(), name='avis-commande'),
    
    # --- Prestataires ---
    path('avis/prestataire/<uuid:id_prestataire>/', AvisPrestataireView.as_view(), name='avis-prestataire'),
    path('prestataire/<uuid:id_prestataire>/stats/', PrestataireStatsView.as_view(), name='prestataire-stats'),
    path('avis/<uuid:id_avis>/reponse/', ReponseAvisCreateUpdateView.as_view(), name='reponse-avis'),
    
    # --- Signalement ---
    path('avis/<uuid:id_avis>/signaler/', SignalementCreateView.as_view(), name='signalement-create'),
    
    # Note: Les routes admin (SignalementAdminListView, SignalementAdminProcessView)
    # peuvent être intégrées ici ou dans un urls_admin.py séparé.
    path('admin/avis/signalements/', SignalementAdminListView.as_view(), name='admin-signalement-list'),
    path('admin/avis/signalements/<uuid:id_signalement>/', SignalementAdminProcessView.as_view(), name='admin-signalement-process'),
]
