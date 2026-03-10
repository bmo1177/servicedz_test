"""
accounts/models.py
Smart Local Platform — Groupe 1
Modèles: Wilaya, Commune, Utilisateur (Custom User), Profil,
         HistoriqueConnexion, TokenReinitialisationMdp
"""

import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone


# ══════════════════════════════════════════════
# LOCALISATION
# ══════════════════════════════════════════════

class Wilaya(models.Model):
    code = models.CharField(max_length=10)
    nom_ar = models.CharField(max_length=100)
    nom_fr = models.CharField(max_length=100)

    class Meta:
        db_table = 'wilaya'
        verbose_name_plural = 'Wilayas'

    def __str__(self):
        return f"{self.code} - {self.nom_fr}"


class Commune(models.Model):
    wilaya = models.ForeignKey(
        Wilaya,
        on_delete=models.CASCADE,
        related_name='communes',
        db_column='id_wilaya',
    )
    code = models.CharField(max_length=10)
    nom_ar = models.CharField(max_length=100)
    nom_fr = models.CharField(max_length=100)

    class Meta:
        db_table = 'commune'
        verbose_name_plural = 'Communes'

    def __str__(self):
        return f"{self.code} - {self.nom_fr}"




# ══════════════════════════════════════════════
# UTILISATEUR (Custom Base User)
# ══════════════════════════════════════════════

class UtilisateurManager(BaseUserManager):
    """Manager personnalisé pour le modèle Utilisateur (email comme identifiant)."""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'adresse email est obligatoire.")
        email = self.normalize_email(email)
        extra_fields.setdefault('est_actif', True)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('est_actif', True)
        extra_fields.setdefault('est_staff', True)
        extra_fields.setdefault('est_superuser', True)

        if extra_fields.get('est_staff') is not True:
            raise ValueError('Le superuser doit avoir est_staff=True.')
        if extra_fields.get('est_superuser') is not True:
            raise ValueError('Le superuser doit avoir est_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class Utilisateur(AbstractBaseUser, PermissionsMixin):
    """
    Modèle utilisateur personnalisé.
    Utilise l'email comme identifiant principal et un UUID comme clé primaire.
    Le rôle est géré via un champ ENUM (TextChoices) pour simplifier l'architecture.
    """

    class RoleChoices(models.TextChoices):
        ADMIN = 'admin', 'Administrateur'
        CONTRACTOR = 'contractor', 'Prestataire'
        CUSTOMER = 'customer', 'Demandeur'

    id_utilisateur = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    email = models.EmailField(max_length=255, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    avatar_url = models.CharField(max_length=500, blank=True, null=True)

    # Rôle (ENUM)
    role = models.CharField(
        max_length=20,
        choices=RoleChoices.choices,
        default=RoleChoices.CUSTOMER,
    )

    # Flags
    est_actif = models.BooleanField(default=True)
    est_staff = models.BooleanField(default=False)
    est_superuser = models.BooleanField(default=False)

    # Dates
    date_inscription = models.DateTimeField(default=timezone.now)

    objects = UtilisateurManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom', 'prenom']

    class Meta:
        db_table = 'utilisateur'
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'

    # ── Django PermissionsMixin compatibility ──
    @property
    def is_active(self):
        return self.est_actif

    @property
    def is_staff(self):
        return self.est_staff

    @property
    def is_superuser(self):
        return self.est_superuser

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.email})"


# ══════════════════════════════════════════════
# PROFIL
# ══════════════════════════════════════════════

class Profil(models.Model):
    id_profil = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.OneToOneField(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='profil',
        db_column='id_utilisateur',
    )
    bio = models.TextField(blank=True, null=True)
    commune = models.ForeignKey(
        Commune,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='profils',
        db_column='id_commune',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'profil'

    def __str__(self):
        return f"Profil de {self.utilisateur.email}"


# ══════════════════════════════════════════════
# HISTORIQUE CONNEXION
# ══════════════════════════════════════════════

class HistoriqueConnexion(models.Model):
    id_historique = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.SET_NULL,
        null=True,
        related_name='historique_connexions',
        db_column='id_utilisateur',
    )
    ip_adresse = models.GenericIPAddressField()
    succes = models.BooleanField()
    timestamp = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'historique_connexion'
        ordering = ['-timestamp']

    def __str__(self):
        status = "✓" if self.succes else "✗"
        return f"{status} {self.utilisateur} @ {self.ip_adresse}"


# ══════════════════════════════════════════════
# TOKEN RÉINITIALISATION MOT DE PASSE
# ══════════════════════════════════════════════

class TokenReinitialisationMdp(models.Model):
    id_token = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='tokens_reinitialisation',
        db_column='id_utilisateur',
    )
    token = models.UUIDField(default=uuid.uuid4, unique=True)
    expire_le = models.DateTimeField()
    est_utilise = models.BooleanField(default=False)

    class Meta:
        db_table = 'token_reinitialisation_mdp'

    def __str__(self):
        return f"Reset token for {self.utilisateur.email}"

    @property
    def est_expire(self):
        return timezone.now() > self.expire_le
