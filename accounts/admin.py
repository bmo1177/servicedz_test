"""
accounts/admin.py
Smart Local Platform — Groupe 1
Configuration admin avec list_display, list_filter, search_fields
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    Wilaya, Commune, Utilisateur, Profil,
    HistoriqueConnexion, TokenReinitialisationMdp,
)


# ──────────────────────────────────────────────
# Utilisateur
# ──────────────────────────────────────────────

class ProfilInline(admin.StackedInline):
    model = Profil
    can_delete = False
    verbose_name_plural = 'Profil'
    fk_name = 'utilisateur'


@admin.register(Utilisateur)
class UtilisateurAdmin(BaseUserAdmin):
    model = Utilisateur
    inlines = [ProfilInline]

    list_display = (
        'email', 'nom', 'prenom', 'role',
        'est_actif', 'est_staff', 'est_superuser', 'date_inscription',
    )
    list_filter = ('role', 'est_actif', 'est_staff', 'est_superuser')
    search_fields = ('email', 'nom', 'prenom', 'telephone')
    ordering = ('-date_inscription',)
    readonly_fields = ('id_utilisateur', 'date_inscription')

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informations personnelles', {
            'fields': ('nom', 'prenom', 'telephone', 'avatar_url'),
        }),
        ('Rôle & Permissions', {
            'fields': ('role', 'est_actif', 'est_staff', 'est_superuser'),
        }),
        ('Métadonnées', {
            'fields': ('id_utilisateur', 'date_inscription'),
            'classes': ('collapse',),
        }),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom', 'prenom', 'password1', 'password2', 'role'),
        }),
    )




# ──────────────────────────────────────────────
# Localisation
# ──────────────────────────────────────────────

@admin.register(Wilaya)
class WilayaAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'nom_fr', 'nom_ar')
    search_fields = ('code', 'nom_fr', 'nom_ar')


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'nom_fr', 'nom_ar', 'wilaya')
    list_filter = ('wilaya',)
    search_fields = ('code', 'nom_fr', 'nom_ar')


# ──────────────────────────────────────────────
# Profil
# ──────────────────────────────────────────────

@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ('utilisateur', 'commune', 'created_at')
    list_filter = ('commune',)
    search_fields = ('utilisateur__email', 'utilisateur__nom')
    raw_id_fields = ('utilisateur',)


# ──────────────────────────────────────────────
# Historique Connexion
# ──────────────────────────────────────────────

@admin.register(HistoriqueConnexion)
class HistoriqueConnexionAdmin(admin.ModelAdmin):
    list_display = ('utilisateur', 'ip_adresse', 'succes', 'timestamp')
    list_filter = ('succes', 'timestamp')
    search_fields = ('utilisateur__email', 'ip_adresse')
    readonly_fields = ('id_historique', 'utilisateur', 'ip_adresse', 'succes', 'timestamp')
    date_hierarchy = 'timestamp'

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


# ──────────────────────────────────────────────
# Token Réinitialisation
# ──────────────────────────────────────────────

@admin.register(TokenReinitialisationMdp)
class TokenReinitialisationMdpAdmin(admin.ModelAdmin):
    list_display = ('utilisateur', 'token', 'expire_le', 'est_utilise')
    list_filter = ('est_utilise',)
    search_fields = ('utilisateur__email',)
    readonly_fields = ('id_token', 'token')
