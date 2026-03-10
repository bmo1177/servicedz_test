from rest_framework import serializers
from .models import UserWhatsAppPreference, WhatsAppTemplate, WhatsAppMessage

class WhatsAppSendSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)
    template_name = serializers.CharField(max_length=100)
    template_variables = serializers.ListField(
        child=serializers.CharField(), required=False, default=list
    )
    language = serializers.ChoiceField(choices=[('fr', 'French'), ('ar', 'Arabic')], default='fr')

class WhatsAppVerifyPhoneSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)

class WhatsAppConfirmPhoneSerializer(serializers.Serializer):
    verification_code = serializers.CharField(max_length=6)

class WhatsAppPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserWhatsAppPreference
        fields = ['whatsapp_opted_in', 'whatsapp_phone', 'phone_verified', 
                  'preferred_language', 'notification_types', 'updated_at']
        read_only_fields = ['phone_verified', 'updated_at']

class WhatsAppTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = WhatsAppTemplate
        fields = ['id_template', 'template_name', 'template_language', 
                  'template_body', 'template_variables', 'status', 'category']

class WhatsAppMessageSerializer(serializers.ModelSerializer):
    utilisateur_nom = serializers.CharField(source='id_utilisateur.nom', read_only=True)
    commande_titre = serializers.CharField(source='id_commande.titre', read_only=True)
    
    class Meta:
        model = WhatsAppMessage
        fields = ['id_message', 'id_utilisateur', 'utilisateur_nom', 'id_commande', 
                  'commande_titre', 'phone_number', 'template_name', 'status', 
                  'sent_at', 'delivered_at', 'cost_dzd', 'created_at']

class WhatsAppStatsSerializer(serializers.Serializer):
    total_sent = serializers.IntegerField(default=0)
    total_delivered = serializers.IntegerField(default=0)
    total_failed = serializers.IntegerField(default=0)
    total_cost_dzd = serializers.DecimalField(max_digits=10, decimal_places=2, default=0)
    delivery_rate = serializers.DecimalField(max_digits=5, decimal_places=2, default=0)
    messages_by_status = serializers.DictField(child=serializers.IntegerField(), default=dict)
    messages_by_template = serializers.DictField(child=serializers.IntegerField(), default=dict)
