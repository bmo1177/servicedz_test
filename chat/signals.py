"""
chat/signals.py
Smart Local Platform — Groupe 5
Signaux pour automatiser la création des conversations et notifications
"""

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Message, Conversation, Notification
from commandes.models import Commande

@receiver(post_save, sender=Commande)
def creer_conversation_sur_acceptation(sender, instance, created, **kwargs):
    """
    Optionnel : Créer une conversation vide dès que la commande est acceptée et 
    qu'un prestataire y est rattaché, si elle n'existe pas déjà.
    """
    if instance.prestataire and instance.demandeur:
        # Tente de la créer/mettre à jour (selon les besoins)
        # Mais souvent, on la crée dès le statut 'acceptee' ou au premier message.
        # Pour être robuste, vérifier si elle n'existe pas déjà:
        Conversation.objects.get_or_create(
            commande=instance,
            participant_1=instance.demandeur.utilisateur,
            participant_2=instance.prestataire.utilisateur,
        )


@receiver(post_save, sender=Message)
def gerer_message_notifications(sender, instance, created, **kwargs):
    """
    Lors de la création d'un message :
    1. Met à jour la Conversation.
    2. Crée une Notification pour le destinataire.
    """
    if created:
        # Récupération ou création de la conversation associée
        conv, _ = Conversation.objects.get_or_create(
            commande=instance.commande,
            defaults={
                'participant_1': instance.expediteur,
                'participant_2': instance.destinataire,
            }
        )
        
        # Mise à jour de la conversation
        conv.dernier_message_id = instance.id_message
        conv.dernier_message_date = instance.date_envoi
        
        # Incrémenter le compteur de non lu si l'expéditeur l'a posté
        # Le destinataire de ce message a maintenant un message non lu.
        # Pour simplifier on stocke juste un compteur global.
        conv.non_lu_compteur += 1 
        conv.save()
        
        # Générer une notification
        Notification.objects.create(
            utilisateur=instance.destinataire,
            message=instance,
            type_notification=Notification.TypeNotificationChoices.NOUVEAU_MESSAGE
        )

# on peut imaginer un pre_save sur message.est_lu pour supprimer la notification, 
# mais l'action PUT du read/read-all devra s'en occuper !
