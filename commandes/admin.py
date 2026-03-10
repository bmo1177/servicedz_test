"""
commandes/admin.py
Smart Local Platform — Groupe 3
Administration Django pour les modèles commande.
"""

from django.contrib import admin
from .models import Demandeur, Commande, Proposition, SuiviCommande, Favoris


@admin.register(Demandeur)
class DemandeurAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'created_at']
    search_fields = ['utilisateur__email', 'utilisateur__nom', 'utilisateur__prenom']
    readonly_fields = ['created_at']


class PropositionInline(admin.TabularInline):
    model = Proposition
    extra = 0
    fields = ['prestataire', 'prix_propose_dzd', 'message', 'statut', 'created_at']
    readonly_fields = ['created_at']


class SuiviCommandeInline(admin.TabularInline):
    model = SuiviCommande
    extra = 0
    fields = ['statut', 'commentaire', 'date_heure', 'par_utilisateur']
    readonly_fields = ['date_heure']


@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = [
        'titre', 'demandeur', 'prestataire', 'statut',
        'budget_dzd', 'date_souhaitee', 'created_at',
    ]
    list_filter = ['statut', 'categorie', 'commune']
    list_per_page = 20
    search_fields = [
        'titre', 'description',
        'demandeur__utilisateur__email',
        'prestataire__utilisateur__email',
    ]
    readonly_fields = ['created_at', 'updated_at']
    inlines = [PropositionInline, SuiviCommandeInline]

    fieldsets = (
        ('Commande', {
            'fields': ('titre', 'description', 'statut', 'budget_dzd', 'photos'),
        }),
        ('Participants', {
            'fields': ('demandeur', 'prestataire', 'categorie', 'commune'),
        }),
        ('Planification', {
            'fields': ('adresse_detaillee', 'date_souhaitee', 'heure_souhaitee'),
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
        }),
    )


@admin.register(Proposition)
class PropositionAdmin(admin.ModelAdmin):
    list_display = ['commande', 'prestataire', 'prix_propose_dzd', 'statut', 'created_at']
    list_filter = ['statut']
    search_fields = ['commande__titre', 'prestataire__utilisateur__email']


@admin.register(SuiviCommande)
class SuiviCommandeAdmin(admin.ModelAdmin):
    list_display = ['commande', 'statut', 'date_heure', 'par_utilisateur']
    list_filter = ['statut']
    readonly_fields = ['date_heure']


@admin.register(Favoris)
class FavorisAdmin(admin.ModelAdmin):
    list_display = ['demandeur', 'prestataire', 'service', 'created_at']
    search_fields = [
        'demandeur__utilisateur__email',
        'prestataire__utilisateur__email',
    ]
