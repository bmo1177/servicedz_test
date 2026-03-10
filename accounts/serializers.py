"""
accounts/serializers.py
Smart Local Platform — Groupe 1
Serializers: UtilisateurSerializer, RegisterSerializer, CustomTokenObtainPairSerializer,
             PasswordResetRequestSerializer, PasswordResetConfirmSerializer
"""

import uuid
from datetime import timedelta
from django.utils import timezone
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Utilisateur, Profil, TokenReinitialisationMdp


# ──────────────────────────────────────────────
# Lecture des données utilisateur
# ──────────────────────────────────────────────

class ProfilSerializer(serializers.ModelSerializer):
    commune_nom = serializers.CharField(source='commune.nom_fr', read_only=True, default=None)

    class Meta:
        model = Profil
        fields = ['id_profil', 'bio', 'commune', 'commune_nom', 'created_at']


class UtilisateurSerializer(serializers.ModelSerializer):
    profil = ProfilSerializer(read_only=True)

    class Meta:
        model = Utilisateur
        fields = [
            'id_utilisateur', 'email', 'nom', 'prenom',
            'telephone', 'avatar_url', 'role',
            'est_actif', 'date_inscription', 'profil',
        ]
        read_only_fields = fields


# ──────────────────────────────────────────────
# Inscription
# ──────────────────────────────────────────────

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    role = serializers.CharField(write_only=True, required=False, default='customer')

    class Meta:
        model = Utilisateur
        fields = [
            'email', 'password', 'nom', 'prenom',
            'telephone', 'role',
        ]

    def validate_role(self, value):
        """Valide que le rôle est autorisé pour l'auto-inscription."""
        allowed = ['customer', 'contractor']
        if value not in allowed:
            raise serializers.ValidationError(
                f"Le rôle doit être l'un des suivants : {', '.join(allowed)}"
            )
        return value

    def create(self, validated_data):
        password = validated_data.pop('password')

        utilisateur = Utilisateur.objects.create_user(
            password=password,
            **validated_data,
        )

        # Créer un profil vide automatiquement
        Profil.objects.create(utilisateur=utilisateur)

        if utilisateur.role == 'customer':
            from commandes.models import Demandeur
            Demandeur.objects.create(utilisateur=utilisateur)

        return utilisateur


# ──────────────────────────────────────────────
# JWT Login — payload enrichi (role, nom, prenom)
# ──────────────────────────────────────────────

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Ajoute role, nom et prenom dans le payload du JWT
    pour que le Frontend React puisse y accéder directement.
    """

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Données supplémentaires dans le token
        token['nom'] = user.nom
        token['prenom'] = user.prenom
        token['role'] = user.role

        return token


# ──────────────────────────────────────────────
# Password Reset — Demande (email → token)
# ──────────────────────────────────────────────

class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        try:
            self.user = Utilisateur.objects.get(email=value)
        except Utilisateur.DoesNotExist:
            # On ne révèle pas si l'email existe ou non (sécurité)
            pass
        return value

    def create(self, validated_data):
        user = getattr(self, 'user', None)
        if user is None:
            return None

        # Invalider les anciens tokens non utilisés
        TokenReinitialisationMdp.objects.filter(
            utilisateur=user, est_utilise=False
        ).update(est_utilise=True)

        # Créer un nouveau token (expire dans 1 heure)
        token_obj = TokenReinitialisationMdp.objects.create(
            utilisateur=user,
            expire_le=timezone.now() + timedelta(hours=1),
        )

        # Afficher le lien dans la console pour le développement
        reset_link = f"http://localhost:3000/reset-password/{token_obj.token}"
        print("\n" + "=" * 60)
        print(f"🔑 LIEN DE RÉINITIALISATION (dev uniquement)")
        print(f"   Utilisateur : {user.email}")
        print(f"   Token       : {token_obj.token}")
        print(f"   Lien        : {reset_link}")
        print(f"   Expire      : {token_obj.expire_le}")
        print("=" * 60 + "\n")

        return token_obj


# ──────────────────────────────────────────────
# Password Reset — Confirmation (token + nouveau mdp)
# ──────────────────────────────────────────────

class PasswordResetConfirmSerializer(serializers.Serializer):
    token = serializers.UUIDField()
    new_password = serializers.CharField(min_length=6, write_only=True)

    def validate_token(self, value):
        try:
            token_obj = TokenReinitialisationMdp.objects.get(
                token=value, est_utilise=False
            )
        except TokenReinitialisationMdp.DoesNotExist:
            raise serializers.ValidationError("Token invalide ou déjà utilisé.")

        if token_obj.est_expire:
            raise serializers.ValidationError("Ce token a expiré.")

        self.token_obj = token_obj
        return value

    def save(self):
        token_obj = self.token_obj
        user = token_obj.utilisateur

        user.set_password(self.validated_data['new_password'])
        user.save()

        token_obj.est_utilise = True
        token_obj.save()

        return user
