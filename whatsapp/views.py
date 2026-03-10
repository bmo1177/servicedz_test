from rest_framework import generics, status, views, viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from decimal import Decimal
import random
import requests
from django.conf import settings

from .models import UserWhatsAppPreference, WhatsAppTemplate, WhatsAppMessage
from .serializers import (
    WhatsAppSendSerializer, WhatsAppVerifyPhoneSerializer,
    WhatsAppConfirmPhoneSerializer, WhatsAppPreferenceSerializer,
    WhatsAppTemplateSerializer, WhatsAppMessageSerializer, WhatsAppStatsSerializer
)
from .permissions import CanManageWhatsApp, CanManageOwnPreferences

# 1. Send WhatsApp Message API
class WhatsAppSendView(views.APIView):
    permission_classes = [CanManageWhatsApp]
    
    def post(self, request, *args, **kwargs):
        serializer = WhatsAppSendSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        # MOCK sending message using requests to simulate Meta API Call
        url = f"https://graph.facebook.com/v19.0/{settings.WHATSAPP_PHONE_NUMBER_ID}/messages"
        headers = {
            "Authorization": f"Bearer {settings.WHATSAPP_API_TOKEN}",
            "Content-Type": "application/json"
        }
        payload = {
            "messaging_product": "whatsapp",
            "to": phone_number,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {"code": serializer.validated_data.get('language', 'fr')}
            }
        }
        
        # In a real environment, you would uncomment the following lines:
        # response = requests.post(url, headers=headers, json=payload)
        # if response.status_code == 200:
        #     wa_msg_id = response.json().get('messages')[0].get('id')
        #     status_msg = WhatsAppMessage.StatusChoices.SENT
        # else:
        #     status_msg = WhatsAppMessage.StatusChoices.FAILED
        
        # For simulation, we mock a successful response:
        wa_msg_id = f"wamid.{random.randint(1000, 9999)}"
        status_msg = WhatsAppMessage.StatusChoices.SENT

        msg = WhatsAppMessage.objects.create(
            id_utilisateur=request.user,
            phone_number=phone_number,
            template_name=template_name,
            status=status_msg,
            sent_at=timezone.now(),
            whatsapp_message_id=wa_msg_id,
            cost_dzd=Decimal('7.50') # Example cost
        )
        return Response({"status": "Message sent", "message_id": msg.id_message}, status=status.HTTP_200_OK)

# 2. Verify Phone
class WhatsAppVerifyPhoneView(views.APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = WhatsAppVerifyPhoneSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone_number']
        
        pref, created = UserWhatsAppPreference.objects.get_or_create(id_utilisateur=request.user)
        pref.whatsapp_phone = phone
        pref.verification_code = '123456' # Mock code
        pref.verification_sent_at = timezone.now()
        pref.save()

        # In reality, trigger SMS/WhatsApp send here
        return Response({"status": "Verification code sent to " + phone}, status=status.HTTP_200_OK)

# 3. Confirm Phone
class WhatsAppConfirmPhoneView(views.APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = WhatsAppConfirmPhoneSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        code = serializer.validated_data['verification_code']
        
        try:
            pref = UserWhatsAppPreference.objects.get(id_utilisateur=request.user)
        except UserWhatsAppPreference.DoesNotExist:
            return Response({"error": "Preferences not found"}, status=status.HTTP_404_NOT_FOUND)
            
        if pref.verification_code == code:
            pref.phone_verified = True
            pref.verified_at = timezone.now()
            pref.verification_code = None
            pref.save()
            return Response({"status": "Phone verified successfully"}, status=status.HTTP_200_OK)
        return Response({"error": "Invalid code"}, status=status.HTTP_400_BAD_REQUEST)

# 4 & 5. Preferences GET/PUT
class WhatsAppPreferenceView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated, CanManageOwnPreferences]
    serializer_class = WhatsAppPreferenceSerializer

    def get_object(self):
        pref, _ = UserWhatsAppPreference.objects.get_or_create(id_utilisateur=self.request.user)
        self.check_object_permissions(self.request, pref)
        return pref

# 6, 7 & 8. Templates List/Create/Update
class WhatsAppTemplateViewSet(viewsets.ModelViewSet):
    permission_classes = [CanManageWhatsApp] # Only Admin
    serializer_class = WhatsAppTemplateSerializer
    queryset = WhatsAppTemplate.objects.all()

# 9. List Messages (Analytics)
class WhatsAppMessageListView(generics.ListAPIView):
    permission_classes = [CanManageWhatsApp] # Only Admin
    serializer_class = WhatsAppMessageSerializer
    queryset = WhatsAppMessage.objects.all().order_by('-created_at')

# 10. WhatsApp Stats
class WhatsAppStatsView(views.APIView):
    permission_classes = [CanManageWhatsApp] # Only Admin

    def get(self, request, *args, **kwargs):
        total = WhatsAppMessage.objects.count()
        delivered = WhatsAppMessage.objects.filter(status=WhatsAppMessage.StatusChoices.DELIVERED).count()
        failed = WhatsAppMessage.objects.filter(status=WhatsAppMessage.StatusChoices.FAILED).count()
        
        cost_sum = sum(msg.cost_dzd for msg in WhatsAppMessage.objects.all())

        data = {
            "total_sent": total,
            "total_delivered": delivered,
            "total_failed": failed,
            "total_cost_dzd": cost_sum,
            "delivery_rate": (delivered / total * 100) if total > 0 else 0,
            "messages_by_status": {
                "sent": WhatsAppMessage.objects.filter(status='sent').count(),
                "delivered": delivered,
                "read": WhatsAppMessage.objects.filter(status='read').count(),
                "failed": failed,
                "pending": WhatsAppMessage.objects.filter(status='pending').count(),
            },
            "messages_by_template": {}
        }
        
        serializer = WhatsAppStatsSerializer(data=data)
        serializer.is_valid()
        return Response(serializer.data, status=status.HTTP_200_OK)
