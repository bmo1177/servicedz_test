"""
chat/serializers.py
Smart Local Platform — Groupe 5
Sérialiseurs pour Message, Conversation, Signalement et Notification.
"""

from rest_framework import serializers
from .models import Message, Conversation, SignalementMessage, Notification
from commandes.models import Commande

class MessageSerializer(serializers.ModelSerializer):
    """
    Serializer pour la lecture et la création de messages.
    """
    est_moi = serializers.SerializerMethodField()
    expediteur_nom = serializers.CharField(source='expediteur.nom', read_only=True)
    expediteur_prenom = serializers.CharField(source='expediteur.prenom', read_only=True)
    
    class Meta:
        model = Message
        fields = [
            'id_message', 'commande', 'expediteur', 'destinataire', 
            'contenu', 'type_message', 'piece_jointe_url', 'est_lu', 
            'date_envoi', 'date_lecture', 'est_supprime', 'est_moi',
            'expediteur_nom', 'expediteur_prenom'
        ]
        read_only_fields = [
            'id_message', 'expediteur', 'est_lu', 'date_envoi', 
            'date_lecture', 'est_supprime', 'destinataire'
        ]

    def get_est_moi(self, obj):
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            return obj.expediteur == request.user
        return False

    def validate(self, attrs):
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Utilisateur non authentifié.")

        commande = attrs.get('commande')
        # Vérifier que le message a du contenu (sauf s'il a une pj)
        contenu = attrs.get('contenu', '').strip()
        type_message = attrs.get('type_message', Message.TypeMessageChoices.TEXT)
        pj_url = attrs.get('piece_jointe_url')

        if not contenu and type_message == Message.TypeMessageChoices.TEXT:
            raise serializers.ValidationError({"contenu": "Le contenu du message textuel ne peut pas être vide."})
        
        if not contenu and type_message != Message.TypeMessageChoices.TEXT and not pj_url:
             raise serializers.ValidationError({"piece_jointe_url": "Une pièce jointe est requise."})

        # Extraire le destinataire depuis la commande
        user = request.user
        is_demandeur = (commande.demandeur.utilisateur == user)
        is_prestataire = (commande.prestataire and commande.prestataire.utilisateur == user)
        
        if not is_demandeur and not is_prestataire:
             raise serializers.ValidationError("Vous ne faites pas partie de cette commande.")
             
        if not commande.prestataire:
             raise serializers.ValidationError("Cette commande n'a pas encore de prestataire affecté.")

        # L'expéditeur est l'utilisateur connecté, le dest est l'autre
        attrs['expediteur'] = user
        if is_demandeur:
             attrs['destinataire'] = commande.prestataire.utilisateur
        else:
             attrs['destinataire'] = commande.demandeur.utilisateur

        return attrs


class ConversationSerializer(serializers.ModelSerializer):
    """
    Serializer pour récupérer l'historique des conversations de l'utilisateur.
    """
    autre_participant_nom = serializers.SerializerMethodField()
    autre_participant_prenom = serializers.SerializerMethodField()
    commande_titre = serializers.CharField(source='commande.titre', read_only=True)

    class Meta:
        model = Conversation
        fields = [
            'id_conversation', 'commande', 'commande_titre', 
            'dernier_message_id', 'dernier_message_date', 'non_lu_compteur',
            'autre_participant_nom', 'autre_participant_prenom'
        ]

    def _get_autre_participant(self, obj):
        request = self.context.get('request')
        if not request: return None
        if obj.participant_1 == request.user:
            return obj.participant_2
        return obj.participant_1

    def get_autre_participant_nom(self, obj):
        autre = self._get_autre_participant(obj)
        return autre.nom if autre else None

    def get_autre_participant_prenom(self, obj):
        autre = self._get_autre_participant(obj)
        return autre.prenom if autre else None


class SignalementMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SignalementMessage
        fields = ['id_signalement', 'message', 'motif', 'statut', 'created_at']
        read_only_fields = ['id_signalement', 'statut', 'created_at']

    def validate(self, attrs):
        request = self.context.get('request')
        message = attrs.get('message')
        if message.expediteur == request.user:
            raise serializers.ValidationError("Vous ne pouvez pas signaler votre propre message.")
        return attrs


class SignalementAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = SignalementMessage
        fields = '__all__'


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id_notification', 'message', 'type_notification', 'est_lue', 'created_at']
