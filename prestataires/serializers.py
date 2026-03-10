"""
prestataires/serializers.py
Smart Local Platform — Groupe 2
Serializers pour les modèles Prestataire, CategorieService, ServiceOffre,
Disponibilite et DocumentPrestataire.
"""

from rest_framework import serializers
from .models import (
    CategorieService,
    Prestataire,
    ServiceOffre,
    Disponibilite,
    DocumentPrestataire,
)


# ──────────────────────────────────────────────
# Catégorie de Service
# ──────────────────────────────────────────────

class CategorieServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategorieService
        fields = ['id_categorie', 'nom_fr', 'nom_ar', 'nom_en', 'icone', 'est_actif']
        read_only_fields = ['id_categorie']


# ──────────────────────────────────────────────
# Prestataire — Lecture
# ──────────────────────────────────────────────

class PrestaireReadSerializer(serializers.ModelSerializer):
    """Sérialiseur de lecture pour le profil prestataire (profil complet)."""
    email = serializers.EmailField(source='utilisateur.email', read_only=True)
    nom = serializers.CharField(source='utilisateur.nom', read_only=True)
    prenom = serializers.CharField(source='utilisateur.prenom', read_only=True)
    telephone = serializers.CharField(source='utilisateur.telephone', read_only=True)

    class Meta:
        model = Prestataire
        fields = [
            'id_prestataire', 'email', 'nom', 'prenom', 'telephone',
            'nom_entreprise', 'description', 'experience_annees',
            'est_verifie', 'taux_reponse_minutes',
            'certifications', 'communes_couvertes',
            'created_at', 'updated_at',
        ]
        read_only_fields = fields


# ──────────────────────────────────────────────
# Prestataire — Inscription
# ──────────────────────────────────────────────

class PrestataireRegisterSerializer(serializers.ModelSerializer):
    """Sérialiseur pour l'inscription en tant que prestataire."""

    class Meta:
        model = Prestataire
        fields = [
            'nom_entreprise', 'description', 'experience_annees',
            'certifications', 'communes_couvertes',
        ]

    def validate(self, attrs):
        user = self.context['request'].user
        if user.role != 'contractor':
            raise serializers.ValidationError(
                "Seuls les utilisateurs avec le rôle 'contractor' peuvent s'inscrire comme prestataire."
            )
        if Prestataire.objects.filter(utilisateur=user).exists():
            raise serializers.ValidationError(
                "Vous êtes déjà inscrit comme prestataire."
            )
        return attrs

    def create(self, validated_data):
        validated_data['utilisateur'] = self.context['request'].user
        return super().create(validated_data)


# ──────────────────────────────────────────────
# Prestataire — Mise à jour du profil
# ──────────────────────────────────────────────

class PrestataireUpdateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour la mise à jour du profil prestataire."""

    class Meta:
        model = Prestataire
        fields = [
            'nom_entreprise', 'description', 'experience_annees',
            'taux_reponse_minutes', 'certifications', 'communes_couvertes',
        ]


# ──────────────────────────────────────────────
# Service Offre
# ──────────────────────────────────────────────

class ServiceOffreSerializer(serializers.ModelSerializer):
    """Sérialiseur pour les services proposés par un prestataire."""
    categorie_nom = serializers.CharField(
        source='categorie.nom_fr', read_only=True
    )

    class Meta:
        model = ServiceOffre
        fields = [
            'id_offre', 'prestataire', 'categorie', 'categorie_nom',
            'titre', 'description', 'prix_dzd',
            'duree_estimee_minutes', 'est_disponible', 'created_at',
        ]
        read_only_fields = ['id_offre', 'prestataire', 'created_at']

    def create(self, validated_data):
        # Le prestataire est déduit de l'utilisateur connecté
        user = self.context['request'].user
        prestataire = Prestataire.objects.get(utilisateur=user)
        validated_data['prestataire'] = prestataire
        return super().create(validated_data)


# ──────────────────────────────────────────────
# Disponibilité
# ──────────────────────────────────────────────

class DisponibiliteSerializer(serializers.ModelSerializer):
    jour_label = serializers.CharField(
        source='get_jour_semaine_display', read_only=True
    )

    class Meta:
        model = Disponibilite
        fields = [
            'id_dispo', 'prestataire', 'jour_semaine', 'jour_label',
            'heure_debut', 'heure_fin', 'est_disponible',
        ]
        read_only_fields = ['id_dispo', 'prestataire']


# ──────────────────────────────────────────────
# Document Prestataire
# ──────────────────────────────────────────────

class DocumentPrestataireSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentPrestataire
        fields = [
            'id_document', 'prestataire', 'type_document',
            'fichier_url', 'est_verifie', 'date_upload',
        ]
        read_only_fields = ['id_document', 'prestataire', 'est_verifie', 'date_upload']


# ──────────────────────────────────────────────
# Admin — Vérification
# ──────────────────────────────────────────────

class PrestataireVerifySerializer(serializers.ModelSerializer):
    """Sérialiseur admin pour vérifier/valider un prestataire."""

    class Meta:
        model = Prestataire
        fields = ['est_verifie']
