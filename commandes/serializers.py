"""
commandes/serializers.py
Smart Local Platform — Groupe 3
Serializers pour les modèles Demandeur, Commande, Proposition,
SuiviCommande et Favoris.
"""

from rest_framework import serializers
from .models import (
    Demandeur, Commande, Proposition, SuiviCommande, Favoris,
    Avis, ReponseAvis, Signalement, StatistiquesPrestataire,
)
from prestataires.serializers import PrestaireReadSerializer


# ──────────────────────────────────────────────
# Demandeur
# ──────────────────────────────────────────────

class DemandeurReadSerializer(serializers.ModelSerializer):
    """Sérialiseur de lecture pour le profil demandeur."""
    email = serializers.EmailField(source='utilisateur.email', read_only=True)
    nom = serializers.CharField(source='utilisateur.nom', read_only=True)
    prenom = serializers.CharField(source='utilisateur.prenom', read_only=True)
    telephone = serializers.CharField(source='utilisateur.telephone', read_only=True)

    class Meta:
        model = Demandeur
        fields = [
            'id_demandeur', 'email', 'nom', 'prenom', 'telephone',
            'communes_favoris', 'created_at',
        ]
        read_only_fields = fields


class DemandeurRegisterSerializer(serializers.ModelSerializer):
    """Sérialiseur pour l'inscription en tant que demandeur."""

    class Meta:
        model = Demandeur
        fields = ['communes_favoris']

    def validate(self, attrs):
        user = self.context['request'].user
        if user.role != 'customer':
            raise serializers.ValidationError(
                "Seuls les utilisateurs avec le rôle 'customer' peuvent s'inscrire comme demandeur."
            )
        if Demandeur.objects.filter(utilisateur=user).exists():
            raise serializers.ValidationError(
                "Vous êtes déjà inscrit comme demandeur."
            )
        return attrs

    def create(self, validated_data):
        validated_data['utilisateur'] = self.context['request'].user
        return super().create(validated_data)


# ──────────────────────────────────────────────
# Proposition
# ──────────────────────────────────────────────

class PropositionSerializer(serializers.ModelSerializer):
    """Sérialiseur pour les propositions de prestataires."""
    prestataire_detail = PrestaireReadSerializer(source='prestataire', read_only=True)

    class Meta:
        model = Proposition
        fields = [
            'id_proposition', 'commande', 'prestataire', 'prestataire_detail',
            'prix_propose_dzd', 'message', 'statut', 'created_at',
        ]
        read_only_fields = ['id_proposition', 'commande', 'prestataire', 'statut', 'created_at']


class PropositionCreateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour créer une proposition (prestataire)."""

    class Meta:
        model = Proposition
        fields = ['prix_propose_dzd', 'message']


# ──────────────────────────────────────────────
# Suivi Commande
# ──────────────────────────────────────────────

class SuiviCommandeSerializer(serializers.ModelSerializer):
    par_utilisateur_email = serializers.EmailField(
        source='par_utilisateur.email', read_only=True, default=None
    )

    class Meta:
        model = SuiviCommande
        fields = [
            'id_suivi', 'commande', 'statut', 'commentaire',
            'date_heure', 'par_utilisateur', 'par_utilisateur_email',
        ]
        read_only_fields = fields


# ──────────────────────────────────────────────
# Commande
# ──────────────────────────────────────────────

class CommandeReadSerializer(serializers.ModelSerializer):
    """Sérialiseur de lecture complet pour une commande."""
    demandeur_nom = serializers.SerializerMethodField()
    prestataire_nom = serializers.SerializerMethodField()
    categorie_nom = serializers.CharField(source='categorie.nom_fr', read_only=True, default=None)
    commune_nom = serializers.CharField(source='commune.nom_fr', read_only=True, default=None)
    propositions = PropositionSerializer(many=True, read_only=True)
    suivi = SuiviCommandeSerializer(many=True, read_only=True)

    class Meta:
        model = Commande
        fields = [
            'id_commande', 'demandeur', 'demandeur_nom',
            'prestataire', 'prestataire_nom',
            'categorie', 'categorie_nom',
            'commune', 'commune_nom',
            'titre', 'description', 'statut',
            'budget_dzd', 'adresse_detaillee',
            'date_souhaitee', 'heure_souhaitee', 'photos',
            'propositions', 'suivi',
            'created_at', 'updated_at',
        ]
        read_only_fields = fields

    def get_demandeur_nom(self, obj):
        u = obj.demandeur.utilisateur
        return f"{u.prenom} {u.nom}"

    def get_prestataire_nom(self, obj):
        if obj.prestataire:
            u = obj.prestataire.utilisateur
            return f"{u.prenom} {u.nom}"
        return None


class CommandeCreateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour la création d'une commande par le demandeur."""

    class Meta:
        model = Commande
        fields = [
            'categorie', 'commune', 'titre', 'description',
            'budget_dzd', 'adresse_detaillee',
            'date_souhaitee', 'heure_souhaitee', 'photos',
        ]

    def create(self, validated_data):
        user = self.context['request'].user
        demandeur = Demandeur.objects.get(utilisateur=user)
        validated_data['demandeur'] = demandeur
        commande = super().create(validated_data)

        # Entrée de suivi initiale
        SuiviCommande.objects.create(
            commande=commande,
            statut='demandee',
            commentaire='Commande créée par le demandeur.',
            par_utilisateur=user,
        )

        return commande


class CommandeUpdateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour la mise à jour d'une commande."""

    class Meta:
        model = Commande
        fields = [
            'titre', 'description', 'budget_dzd',
            'adresse_detaillee', 'date_souhaitee', 'heure_souhaitee', 'photos',
        ]


class CommandeStatusSerializer(serializers.Serializer):
    """Sérialiseur pour la mise à jour du statut d'une commande."""
    statut = serializers.ChoiceField(choices=Commande.StatutChoices.choices)
    commentaire = serializers.CharField(required=False, allow_blank=True, default='')


# ──────────────────────────────────────────────
# Accepter une proposition
# ──────────────────────────────────────────────

class AcceptPropositionSerializer(serializers.Serializer):
    """Sérialiseur pour accepter une proposition."""
    id_proposition = serializers.UUIDField()


# ──────────────────────────────────────────────
# Favoris
# ──────────────────────────────────────────────

class FavorisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favoris
        fields = [
            'id_favoris', 'demandeur', 'prestataire', 'service', 'created_at',
        ]
        read_only_fields = ['id_favoris', 'demandeur', 'created_at']

    def create(self, validated_data):
        user = self.context['request'].user
        demandeur = Demandeur.objects.get(utilisateur=user)
        validated_data['demandeur'] = demandeur
        return super().create(validated_data)


# ══════════════════════════════════════════════
# ══════════════════════════════════════════════
#              GROUPE 4 : AVIS & FEEDBACK
# ══════════════════════════════════════════════
# ══════════════════════════════════════════════


# ──────────────────────────────────────────────
# Réponse Avis (doit être défini avant AvisReadSerializer)
# ──────────────────────────────────────────────

class ReponseAvisSerializer(serializers.ModelSerializer):
    """Sérialiseur de lecture pour les réponses de prestataires aux avis."""

    class Meta:
        model = ReponseAvis
        fields = ['id_reponse', 'reponse', 'created_at', 'updated_at']
        read_only_fields = fields


class ReponseAvisCreateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour créer/modifier une réponse de prestataire."""

    class Meta:
        model = ReponseAvis
        fields = ['reponse']


# ──────────────────────────────────────────────
# Avis
# ──────────────────────────────────────────────

class AvisCreateSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour la création d'un avis.
    Valide que la commande est terminée et qu'aucun avis n'existe déjà.
    """

    class Meta:
        model = Avis
        fields = ['commande', 'note', 'commentaire']

    def validate_commande(self, value):
        # CRITIQUE : seules les commandes terminées peuvent être reviewées
        if value.statut != 'terminee':
            raise serializers.ValidationError(
                "Vous ne pouvez donner un avis que pour les commandes terminées."
            )
        # Vérifier qu'il n'y a pas déjà un avis pour cette commande par cet utilisateur
        user = self.context['request'].user
        if Avis.objects.filter(commande=value, id_auteur=user).exists():
            raise serializers.ValidationError(
                "Vous avez déjà donné un avis pour cette commande."
            )
        return value

    def validate_note(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "La note doit être entre 1 et 5."
            )
        return value


class AvisReadSerializer(serializers.ModelSerializer):
    """Sérialiseur de lecture complet pour un avis avec réponse imbriquée."""
    auteur_nom = serializers.CharField(source='id_auteur.nom', read_only=True)
    auteur_prenom = serializers.CharField(source='id_auteur.prenom', read_only=True)
    cible_nom = serializers.CharField(source='id_cible.nom', read_only=True)
    cible_prenom = serializers.CharField(source='id_cible.prenom', read_only=True)
    reponse = ReponseAvisSerializer(read_only=True)

    class Meta:
        model = Avis
        fields = [
            'id_avis', 'commande', 'id_auteur', 'auteur_nom', 'auteur_prenom',
            'id_cible', 'cible_nom', 'cible_prenom',
            'note', 'commentaire', 'reponse',
            'est_verifie', 'created_at', 'updated_at',
        ]
        read_only_fields = fields


class AvisUpdateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour la modification d'un avis (dans les 7 jours)."""

    class Meta:
        model = Avis
        fields = ['note', 'commentaire']

    def validate_note(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "La note doit être entre 1 et 5."
            )
        return value


# ──────────────────────────────────────────────
# Signalement
# ──────────────────────────────────────────────

class SignalementCreateSerializer(serializers.ModelSerializer):
    """Sérialiseur pour créer un signalement d'avis."""

    class Meta:
        model = Signalement
        fields = ['avis', 'motif', 'description']

    def validate_avis(self, value):
        user = self.context['request'].user
        # On ne peut pas signaler son propre avis
        if value.id_auteur == user:
            raise serializers.ValidationError(
                "Vous ne pouvez pas signaler votre propre avis."
            )
        return value


class SignalementAdminSerializer(serializers.ModelSerializer):
    """Sérialiseur pour l'affichage et le traitement des signalements (admin)."""
    signaleur_email = serializers.EmailField(
        source='id_signaleur.email', read_only=True
    )
    avis_detail = AvisReadSerializer(source='avis', read_only=True)

    class Meta:
        model = Signalement
        fields = [
            'id_signalement', 'avis', 'avis_detail',
            'id_signaleur', 'signaleur_email',
            'motif', 'description', 'statut',
            'traite_par', 'traite_le', 'created_at',
        ]
        read_only_fields = [
            'id_signalement', 'avis', 'avis_detail',
            'id_signaleur', 'signaleur_email',
            'motif', 'description', 'created_at',
        ]


# ──────────────────────────────────────────────
# Statistiques Prestataire
# ──────────────────────────────────────────────

class PrestataireStatsSerializer(serializers.Serializer):
    """Sérialiseur pour les statistiques agrégées d'un prestataire."""
    id_prestataire = serializers.UUIDField()
    note_moyenne = serializers.DecimalField(max_digits=3, decimal_places=2)
    total_avis = serializers.IntegerField()
    repartition_notes = serializers.DictField()
