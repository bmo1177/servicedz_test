"""
prestataires/admin.py
Smart Local Platform — Groupe 2
Administration Django pour les modèles prestataire.
"""

from django.contrib import admin
from .models import (
    CategorieService,
    Prestataire,
    ServiceOffre,
    Disponibilite,
    DocumentPrestataire,
)


@admin.register(CategorieService)
class CategorieServiceAdmin(admin.ModelAdmin):
    list_display = ['nom_fr', 'nom_ar', 'nom_en', 'icone', 'est_actif']
    list_filter = ['est_actif']
    search_fields = ['nom_fr', 'nom_ar', 'nom_en']


class ServiceOffreInline(admin.TabularInline):
    model = ServiceOffre
    extra = 0
    fields = ['titre', 'categorie', 'prix_dzd', 'duree_estimee_minutes', 'est_disponible']
    readonly_fields = ['created_at']


class DisponibiliteInline(admin.TabularInline):
    model = Disponibilite
    extra = 0
    fields = ['jour_semaine', 'heure_debut', 'heure_fin', 'est_disponible']


class DocumentPrestataireInline(admin.TabularInline):
    model = DocumentPrestataire
    extra = 0
    fields = ['type_document', 'fichier_url', 'est_verifie', 'date_upload']
    readonly_fields = ['date_upload']


@admin.register(Prestataire)
class PrestataireAdmin(admin.ModelAdmin):
    list_display = [
        'utilisateur', 'nom_entreprise', 'experience_annees',
        'est_verifie', 'created_at',
    ]
    list_filter = ['est_verifie', 'experience_annees']
    search_fields = [
        'utilisateur__email', 'utilisateur__nom',
        'utilisateur__prenom', 'nom_entreprise',
    ]
    readonly_fields = ['created_at', 'updated_at']
    inlines = [ServiceOffreInline, DisponibiliteInline, DocumentPrestataireInline]

    fieldsets = (
        ('Utilisateur', {
            'fields': ('utilisateur',),
        }),
        ('Informations Professionnelles', {
            'fields': (
                'nom_entreprise', 'description', 'experience_annees',
                'taux_reponse_minutes', 'certifications', 'communes_couvertes',
            ),
        }),
        ('Vérification', {
            'fields': ('est_verifie',),
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
        }),
    )


@admin.register(ServiceOffre)
class ServiceOffreAdmin(admin.ModelAdmin):
    list_display = ['titre', 'prestataire', 'categorie', 'prix_dzd', 'est_disponible']
    list_filter = ['est_disponible', 'categorie']
    search_fields = ['titre', 'prestataire__utilisateur__email']


@admin.register(Disponibilite)
class DisponibiliteAdmin(admin.ModelAdmin):
    list_display = ['prestataire', 'jour_semaine', 'heure_debut', 'heure_fin', 'est_disponible']
    list_filter = ['jour_semaine', 'est_disponible']


@admin.register(DocumentPrestataire)
class DocumentPrestataireAdmin(admin.ModelAdmin):
    list_display = ['prestataire', 'type_document', 'est_verifie', 'date_upload']
    list_filter = ['type_document', 'est_verifie']
    search_fields = ['prestataire__utilisateur__email']
