import uuid
from django.db import models
from django.conf import settings
from commandes.models import Commande
from chat.models import Notification

class UserWhatsAppPreference(models.Model):
    id_preference = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    id_utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='whatsapp_preference',
        db_column='id_utilisateur',
    )
    whatsapp_opted_in = models.BooleanField(default=False)
    whatsapp_phone = models.CharField(max_length=20, null=True, blank=True)
    phone_verified = models.BooleanField(default=False)
    verification_code = models.CharField(max_length=6, null=True, blank=True)
    verification_sent_at = models.DateTimeField(null=True, blank=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    preferred_language = models.CharField(max_length=10, default='fr')
    notification_types = models.JSONField(default=list) # e.g. ["booking", "review", "password_reset"]
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'user_whatsapp_preference'
        indexes = [
            models.Index(fields=['whatsapp_opted_in']),
        ]

class WhatsAppTemplate(models.Model):
    class StatusChoices(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PENDING_APPROVAL = 'pending_approval', 'Pending Approval'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'

    id_template = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    template_name = models.CharField(max_length=100, unique=True)
    template_language = models.CharField(max_length=10, default='fr')
    template_body = models.TextField()
    template_variables = models.JSONField(default=list)
    whatsapp_template_id = models.CharField(max_length=255, null=True, blank=True)
    status = models.CharField(
        max_length=50,
        choices=StatusChoices.choices,
        default=StatusChoices.DRAFT,
    )
    category = models.CharField(max_length=50, default='UTILITY')
    created_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    rejected_reason = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'whatsapp_template'
        indexes = [
            models.Index(fields=['template_name', 'status']),
        ]

class WhatsAppMessage(models.Model):
    class StatusChoices(models.TextChoices):
        PENDING = 'pending', 'Pending'
        SENT = 'sent', 'Sent'
        DELIVERED = 'delivered', 'Delivered'
        READ = 'read', 'Read'
        FAILED = 'failed', 'Failed'

    id_message = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    id_notification = models.ForeignKey(
        Notification,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='whatsapp_messages',
        db_column='id_notification',
    )
    id_utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='whatsapp_messages',
        db_column='id_utilisateur',
    )
    id_commande = models.ForeignKey(
        Commande,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='whatsapp_messages',
        db_column='id_commande',
    )
    phone_number = models.CharField(max_length=20)
    template_name = models.CharField(max_length=100)
    message_body = models.TextField(null=True, blank=True)
    whatsapp_message_id = models.CharField(max_length=255, null=True, blank=True)
    status = models.CharField(
        max_length=50,
        choices=StatusChoices.choices,
        default=StatusChoices.PENDING,
    )
    error_message = models.TextField(null=True, blank=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    read_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    cost_dzd = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    class Meta:
        db_table = 'whatsapp_message'
        indexes = [
            models.Index(fields=['id_utilisateur', '-created_at']),
            models.Index(fields=['status'], condition=models.Q(status='pending'), name='idx_whatsapp_status'),
            models.Index(fields=['id_commande']),
        ]
