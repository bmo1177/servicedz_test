import uuid
from django.db import models
from accounts.models import Utilisateur
from prestataires.models import Prestataire, ServiceOffre
from django.utils import timezone
from datetime import timedelta

class Recommandation(models.Model):
    TYPE_CHOICES = [
        ('collaborative', 'Collaborative'),
        ('content', 'Content-based'),
        ('popularity', 'Popularity'),
        ('location', 'Location-based'),
    ]

    id_recommandation = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name='recommandations')
    id_prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, null=True, blank=True)
    id_service = models.ForeignKey(ServiceOffre, on_delete=models.CASCADE, null=True, blank=True)
    type_recommandation = models.CharField(max_length=50, choices=TYPE_CHOICES)
    score_confiance = models.DecimalField(max_digits=5, decimal_places=4, default=0)
    raison = models.TextField(null=True, blank=True)
    est_affichee = models.BooleanField(default=False)
    est_cliquee = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=timezone.now() + timedelta(days=1))

    class Meta:
        db_table = 'recommandation'
        indexes = [
            models.Index(fields=['id_utilisateur', 'expires_at']),
            models.Index(fields=['-score_confiance', 'type_recommandation']),
        ]

class MLModelCache(models.Model):
    id_cache = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    model_name = models.CharField(max_length=100)
    input_features = models.JSONField()
    prediction_result = models.JSONField()
    confidence_score = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=timezone.now() + timedelta(days=7))

    class Meta:
        db_table = 'ml_model_cache'
        indexes = [
            models.Index(fields=['model_name', 'expires_at']),
        ]
