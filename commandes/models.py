"""
commandes/models.py
Smart Local Platform — Groupe 3
Modèles: Demandeur, Commande, Proposition, SuiviCommande, Favoris
"""

import uuid
from django.db import models
from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from prestataires.models import Prestataire, CategorieService, ServiceOffre
from accounts.models import Commune


# ══════════════════════════════════════════════
# DEMANDEUR (Profil Étendu Client)
# ══════════════════════════════════════════════

class Demandeur(models.Model):
    """Profil étendu du demandeur (client), lié en OneToOne à Utilisateur."""

    id_demandeur = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='demandeur_profil',
        db_column='id_utilisateur',
    )
    communes_favoris = ArrayField(
        models.IntegerField(), default=list, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'demandeur'
        verbose_name = 'Demandeur'
        verbose_name_plural = 'Demandeurs'

    def __str__(self):
        return f"{self.utilisateur.prenom} {self.utilisateur.nom}"


# ══════════════════════════════════════════════
# COMMANDE (Demande de service / Job)
# ══════════════════════════════════════════════

class Commande(models.Model):
    """
    Demande de service créée par un demandeur.
    Suit un cycle de vie : demandée → acceptée → en_cours → terminée.
    """

    class StatutChoices(models.TextChoices):
        DEMANDEE = 'demandee', 'Demandée'
        ACCEPTEE = 'acceptee', 'Acceptée'
        EN_COURS = 'en_cours', 'En cours'
        TERMINEE = 'terminee', 'Terminée'
        ANNULEE = 'annulee', 'Annulée'
        REFUSEE = 'refusee', 'Refusée'

    id_commande = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    demandeur = models.ForeignKey(
        Demandeur,
        on_delete=models.CASCADE,
        related_name='commandes',
        db_column='id_demandeur',
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='commandes',
        db_column='id_prestataire',
    )
    categorie = models.ForeignKey(
        CategorieService,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='commandes',
        db_column='id_categorie',
    )
    commune = models.ForeignKey(
        Commune,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='commandes',
        db_column='id_commune',
    )
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    statut = models.CharField(
        max_length=50,
        choices=StatutChoices.choices,
        default=StatutChoices.DEMANDEE,
    )
    budget_dzd = models.IntegerField(blank=True, null=True)
    adresse_detaillee = models.TextField(blank=True, null=True)
    date_souhaitee = models.DateField(blank=True, null=True)
    heure_souhaitee = models.TimeField(blank=True, null=True)
    photos = ArrayField(
        models.TextField(), default=list, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'commande'
        verbose_name = 'Commande'
        verbose_name_plural = 'Commandes'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.titre} — {self.get_statut_display()}"


# ══════════════════════════════════════════════
# PROPOSITION (Offre d'un prestataire sur une commande)
# ══════════════════════════════════════════════

class Proposition(models.Model):
    """Proposition/offre soumise par un prestataire pour une commande."""

    class StatutChoices(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        ACCEPTEE = 'acceptee', 'Acceptée'
        REFUSEE = 'refusee', 'Refusée'

    id_proposition = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    commande = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name='propositions',
        db_column='id_commande',
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='propositions',
        db_column='id_prestataire',
    )
    prix_propose_dzd = models.IntegerField()
    message = models.TextField(blank=True, null=True)
    statut = models.CharField(
        max_length=50,
        choices=StatutChoices.choices,
        default=StatutChoices.EN_ATTENTE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'proposition'
        verbose_name = 'Proposition'
        verbose_name_plural = 'Propositions'
        unique_together = ['commande', 'prestataire']

    def __str__(self):
        return f"Proposition {self.prix_propose_dzd} DZD — {self.get_statut_display()}"


# ══════════════════════════════════════════════
# SUIVI COMMANDE (Historique / Timeline)
# ══════════════════════════════════════════════

class SuiviCommande(models.Model):
    """Entrée d'historique pour le suivi du cycle de vie d'une commande."""

    id_suivi = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    commande = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name='suivi',
        db_column='id_commande',
    )
    statut = models.CharField(max_length=50)
    commentaire = models.TextField(blank=True, null=True)
    date_heure = models.DateTimeField(auto_now_add=True)
    par_utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='suivis_commande',
        db_column='par_utilisateur',
    )

    class Meta:
        db_table = 'suivi_commande'
        verbose_name = 'Suivi Commande'
        verbose_name_plural = 'Suivis Commande'
        ordering = ['-date_heure']

    def __str__(self):
        return f"{self.commande.titre} → {self.statut}"


# ══════════════════════════════════════════════
# FAVORIS
# ══════════════════════════════════════════════

class Favoris(models.Model):
    """Prestataire ou service sauvegardé par un demandeur."""

    id_favoris = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    demandeur = models.ForeignKey(
        Demandeur,
        on_delete=models.CASCADE,
        related_name='favoris',
        db_column='id_demandeur',
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='favoris',
        db_column='id_prestataire',
    )
    service = models.ForeignKey(
        ServiceOffre,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='favoris',
        db_column='id_service',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'favoris'
        verbose_name = 'Favori'
        verbose_name_plural = 'Favoris'
        unique_together = ['demandeur', 'prestataire', 'service']

    def __str__(self):
        target = self.prestataire or self.service
        return f"Favori: {self.demandeur} → {target}"


# ══════════════════════════════════════════════
# ══════════════════════════════════════════════
#              GROUPE 4 : AVIS & FEEDBACK
# ══════════════════════════════════════════════
# ══════════════════════════════════════════════


# ══════════════════════════════════════════════
# AVIS (Reviews)
# ══════════════════════════════════════════════

class Avis(models.Model):
    """
    Avis laissé par un demandeur sur un prestataire après une commande terminée.
    Contrainte : un seul avis par commande par utilisateur.
    """

    id_avis = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    commande = models.ForeignKey(
        Commande,
        on_delete=models.CASCADE,
        related_name='avis',
        db_column='id_commande',
    )
    id_auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='avis_donnes',
        db_column='id_auteur',
    )
    id_cible = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='avis_recus',
        db_column='id_cible',
    )
    note = models.IntegerField()  # CHECK 1-5 enforced in clean()
    commentaire = models.TextField(blank=True, null=True)
    est_verifie = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'avis'
        verbose_name = 'Avis'
        verbose_name_plural = 'Avis'
        unique_together = ['commande', 'id_auteur']
        ordering = ['-created_at']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(note__gte=1, note__lte=5),
                name='avis_note_range',
            ),
        ]

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.commande.statut != 'terminee':
            raise ValidationError(
                "Les avis ne peuvent être laissés que pour les commandes terminées."
            )

    def __str__(self):
        return f"Avis {self.note}★ — {self.id_auteur} → {self.id_cible}"


# ══════════════════════════════════════════════
# REPONSE AVIS (Provider Response)
# ══════════════════════════════════════════════

class ReponseAvis(models.Model):
    """Réponse du prestataire à un avis. Une seule réponse par avis."""

    id_reponse = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    avis = models.OneToOneField(
        Avis,
        on_delete=models.CASCADE,
        related_name='reponse',
        db_column='id_avis',
    )
    prestataire = models.ForeignKey(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='reponses_avis',
        db_column='id_prestataire',
    )
    reponse = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'reponse_avis'
        verbose_name = 'Réponse Avis'
        verbose_name_plural = 'Réponses Avis'

    def __str__(self):
        return f"Réponse de {self.prestataire} à avis {self.avis.id_avis}"


# ══════════════════════════════════════════════
# SIGNALEMENT (Report Inappropriate Reviews)
# ══════════════════════════════════════════════

class Signalement(models.Model):
    """Signalement d'un avis inapproprié par un utilisateur."""

    class MotifChoices(models.TextChoices):
        SPAM = 'spam', 'Spam'
        INAPPROPRIE = 'inapproprie', 'Inapproprié'
        FAUX = 'faux', 'Faux avis'
        INSULTE = 'insulte', 'Insulte'
        AUTRE = 'autre', 'Autre'

    class StatutChoices(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        TRAITE = 'traite', 'Traité'
        REJETE = 'rejete', 'Rejeté'

    id_signalement = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    avis = models.ForeignKey(
        Avis,
        on_delete=models.CASCADE,
        related_name='signalements',
        db_column='id_avis',
    )
    id_signaleur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='signalements_faits',
        db_column='id_signaleur',
    )
    motif = models.CharField(
        max_length=50,
        choices=MotifChoices.choices,
    )
    description = models.TextField(blank=True, null=True)
    statut = models.CharField(
        max_length=50,
        choices=StatutChoices.choices,
        default=StatutChoices.EN_ATTENTE,
    )
    traite_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='signalements_traites',
        db_column='traite_par',
    )
    traite_le = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'signalement'
        verbose_name = 'Signalement'
        verbose_name_plural = 'Signalements'
        ordering = ['-created_at']

    def __str__(self):
        return f"Signalement {self.get_motif_display()} — {self.get_statut_display()}"


# ══════════════════════════════════════════════
# STATISTIQUES PRESTATAIRE (Cached Stats)
# ══════════════════════════════════════════════

class StatistiquesPrestataire(models.Model):
    """Statistiques mises en cache pour les notes d'un prestataire."""

    id_stat = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    prestataire = models.OneToOneField(
        Prestataire,
        on_delete=models.CASCADE,
        related_name='statistiques',
        db_column='id_prestataire',
    )
    note_moyenne = models.DecimalField(
        max_digits=3, decimal_places=2, default=0
    )
    total_avis = models.IntegerField(default=0)
    note_5 = models.IntegerField(default=0)
    note_4 = models.IntegerField(default=0)
    note_3 = models.IntegerField(default=0)
    note_2 = models.IntegerField(default=0)
    note_1 = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'statistiques_prestataire'
        verbose_name = 'Statistiques Prestataire'
        verbose_name_plural = 'Statistiques Prestataires'

    def __str__(self):
        return f"Stats {self.prestataire} — {self.note_moyenne}★ ({self.total_avis} avis)"
