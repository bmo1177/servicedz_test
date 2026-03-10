from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    WhatsAppSendView, WhatsAppVerifyPhoneView, WhatsAppConfirmPhoneView,
    WhatsAppPreferenceView, WhatsAppTemplateViewSet, WhatsAppMessageListView,
    WhatsAppStatsView
)
from .webhook import whatsapp_webhook

router = DefaultRouter()
router.register(r'templates', WhatsAppTemplateViewSet, basename='whatsapp-template')

urlpatterns = [
    # Messaging
    path('send/', WhatsAppSendView.as_view(), name='whatsapp-send'),
    
    # Phone Verification
    path('verify-phone/', WhatsAppVerifyPhoneView.as_view(), name='whatsapp-verify'),
    path('confirm-phone/', WhatsAppConfirmPhoneView.as_view(), name='whatsapp-confirm'),
    
    # Preferences
    path('preferences/', WhatsAppPreferenceView.as_view(), name='whatsapp-preference'),
    
    # Analytics
    path('messages/', WhatsAppMessageListView.as_view(), name='whatsapp-messages'),
    path('stats/', WhatsAppStatsView.as_view(), name='whatsapp-stats'),
    
    # Webhook
    path('webhook/', whatsapp_webhook, name='whatsapp-webhook'),
    
    # Templates (router automatically builds /templates/ and /templates/{id}/)
    path('', include(router.urls)),
]
