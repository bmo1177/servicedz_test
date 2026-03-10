from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from commandes.models import Commande
from accounts.models import Utilisateur
from .models import UserWhatsAppPreference, WhatsAppMessage

@receiver(post_save, sender=Utilisateur)
def create_user_whatsapp_preference(sender, instance, created, **kwargs):
    if created:
        pref = UserWhatsAppPreference.objects.create(
            id_utilisateur=instance,
            whatsapp_phone=instance.telephone,
            whatsapp_opted_in=False,
            # For demo, default to phone verified dynamically if telephone is present? Keep false for reality
        )
        if instance.telephone:
            # We assume users can get an 'email_verification' style WA message
            WhatsAppMessage.objects.create(
                id_utilisateur=instance,
                phone_number=instance.telephone,
                template_name='email_verification',
                status=WhatsAppMessage.StatusChoices.PENDING,
            )

@receiver(post_save, sender=Commande)
def notify_commande_events(sender, instance, created, **kwargs):
    try:
        pref_demandeur = UserWhatsAppPreference.objects.get(id_utilisateur=instance.demandeur.utilisateur)
        phone = pref_demandeur.whatsapp_phone
        opted_in = pref_demandeur.whatsapp_opted_in
    except UserWhatsAppPreference.DoesNotExist:
        phone = None
        opted_in = False
        
    if not phone or not opted_in:
        return # Cannot send message to demandeur

    if created:
        # Commande created -> booking_confirmation
        WhatsAppMessage.objects.create(
            id_utilisateur=instance.demandeur.utilisateur,
            id_commande=instance,
            phone_number=phone,
            template_name='booking_confirmation',
            status=WhatsAppMessage.StatusChoices.PENDING
        )
            
    else:
        # Updated
        if instance.statut == 'acceptee':
            WhatsAppMessage.objects.create(
                id_utilisateur=instance.demandeur.utilisateur,
                id_commande=instance,
                phone_number=phone,
                template_name='booking_accepted',
                status=WhatsAppMessage.StatusChoices.PENDING
            )
        elif instance.statut == 'terminee':
            WhatsAppMessage.objects.create(
                id_utilisateur=instance.demandeur.utilisateur,
                id_commande=instance,
                phone_number=phone,
                template_name='booking_completed',
                status=WhatsAppMessage.StatusChoices.PENDING
            )
            # Review reminder logic could be scheduled here (e.g. celery task)
            
