"""
config/urls.py
Smart Local Platform — Point d'entrée URLs
"""

from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Groupe 1 — Auth
    path('api/auth/', include('accounts.urls')),

    # Groupe 2 — Prestataire
    path('api/prestataire/', include('prestataires.urls')),
    path('api/admin/prestataires/', include('prestataires.urls_admin')),

    # Groupe 3 — Demandeur + Commandes
    path('api/', include('commandes.urls')),

    # Groupe 5 — Messagerie (Chat)
    path('api/chat/', include('chat.urls')),
    path('api/admin/chat/', include('chat.urls_admin')),

    # Groupe 8 - Recherche Intelligente
    path('api/search/', include('recherche.urls')),

    # Groupe 9 — Dashboard
    path('api/dashboard/', include('dashboard.urls')),

    # Groupe 10 — WhatsApp Integration
    path('api/whatsapp/', include('whatsapp.urls')),

    # Groupe 11 — AI & Recommendations
    path('api/ai/', include('ai.urls')),

    # API Documentation (pour tous les groupes)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
