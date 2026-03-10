"""
prestataires/models.py
Smart Local Platform — Groupe 2
Modèles: CategorieService, Prestataire, ServiceOffre, Disponibilite, DocumentPrestataire
"""

import uuid
from django.db import models
from django.conf import settings
from django.contrib.postgres.fields import ArrayField


# ══════════════════════════════════════════════
# CATÉGORIE DE SERVICE
# ══════════════════════════════════════════════

class CategorieService(models.Model):
    """Catégorie de services proposés sur la plateforme."""

    id_categorie = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    nom_fr = models.CharField(max_length=100)
    nom_ar = models.CharField(max_length=100)
    nom_en = models.CharField(max_length=100)
    icone = models.CharField(max_length=50, default='wrench')
    est_actif = models.BooleanField(default=True)

    class Meta:
        db_table = 'categorie_service'
        verbose_name = 'Catégorie de Service'
        verbose_name_plural = 'Catégories de Services'

    def __str__(self):
        return self.nom_fr


# ══════════════════════════════════════════════
# PRESTATAIRE (Profil Étendu)
# ══════════════════════════════════════════════

class Prestataire(models.Model):
    """
    Profil étendu du prestataire, lié en OneToOne à Utilisateur.
    Contient les informations professionnelles spécifiques.
    """

    id_prestataire = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='prestataire_profil',
        db_column='id_utilisateur',
    )
    nom_entreprise = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    experience_annees = models.IntegerField(default=0)
    est_verifie = models.BooleanField(default=False)
    taux_reponse_minutes = models.IntegerField(blank=True, null=True)
    certifications = ArrayField(
        models.TextField(), default=list, blank=True
    )
    communes_couvertes = ArrayField(
        models.IntegerField(), default=list, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'prestataire'
        verbose_name = 'Prestataire'
        verbose_name_plural = 'Prestataires'

    def __str__(self):
        return f"{self.utilisateur.prenom} {self.utilisateur.nom} — {self.nom_entreprise or 'Indépendant'}"


# ══════════════════════════════════════════════
# SERVICE OFFRE
# ══════════════════════════════════════════════

class ServiceOffre(models.Model):
    """Service proposé par un prestataire dans une catégorie donnée."""

    id_offre = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='services',
        db_column='id_prestataire',
    )
    categorie = models.ForeignKey(
        CategorieService,
        on_delete=models.CASCADE,
        related_name='services',
        db_column='id_categorie',
    )
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    prix_dzd = models.IntegerField()
    duree_estimee_minutes = models.IntegerField(blank=True, null=True)
    est_disponible = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'service_offre'
        verbose_name = 'Service Offre'
        verbose_name_plural = 'Services Offres'

    def __str__(self):
        return f"{self.titre} ({self.prix_dzd} DZD)"


# ══════════════════════════════════════════════
# DISPONIBILITÉ
# ══════════════════════════════════════════════

class Disponibilite(models.Model):
    """Créneau de disponibilité hebdomadaire d'un prestataire."""

    JOURS = [
        (0, 'Lundi'),
        (1, 'Mardi'),
        (2, 'Mercredi'),
        (3, 'Jeudi'),
        (4, 'Vendredi'),
        (5, 'Samedi'),
        (6, 'Dimanche'),
    ]

    id_dispo = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='disponibilites',
        db_column='id_prestataire',
    )
    jour_semaine = models.IntegerField(choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    est_disponible = models.BooleanField(default=True)

    class Meta:
        db_table = 'disponibilite'
        verbose_name = 'Disponibilité'
        verbose_name_plural = 'Disponibilités'

    def __str__(self):
        return f"{self.get_jour_semaine_display()} {self.heure_debut}–{self.heure_fin}"


# ══════════════════════════════════════════════
# DOCUMENT PRESTATAIRE (Vérification)
# ══════════════════════════════════════════════

class DocumentPrestataire(models.Model):
    """Document soumis par un prestataire pour vérification (identité, diplômes, etc.)."""

    TYPE_CHOICES = [
        ('carte_identite', "Carte d'identité"),
        ('diplome', 'Diplôme'),
        ('certificat', 'Certificat'),
    ]

    id_document = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='documents',
        db_column='id_prestataire',
    )
    type_document = models.CharField(max_length=50, choices=TYPE_CHOICES)
    fichier_url = models.CharField(max_length=500)
    est_verifie = models.BooleanField(default=False)
    date_upload = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'document_prestataire'
        verbose_name = 'Document Prestataire'
        verbose_name_plural = 'Documents Prestataires'

    def __str__(self):
        return f"{self.get_type_document_display()} — {self.prestataire}"
