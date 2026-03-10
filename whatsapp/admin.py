from django.contrib import admin
from .models import UserWhatsAppPreference, WhatsAppTemplate, WhatsAppMessage

@admin.register(UserWhatsAppPreference)
class UserWhatsAppPreferenceAdmin(admin.ModelAdmin):
    list_display = ('id_utilisateur', 'whatsapp_phone', 'whatsapp_opted_in', 'phone_verified', 'preferred_language')
    search_fields = ('whatsapp_phone', 'id_utilisateur__email', 'id_utilisateur__nom')
    list_filter = ('whatsapp_opted_in', 'phone_verified', 'preferred_language')

@admin.register(WhatsAppTemplate)
class WhatsAppTemplateAdmin(admin.ModelAdmin):
    list_display = ('template_name', 'template_language', 'category', 'status', 'created_at')
    search_fields = ('template_name', 'template_body')
    list_filter = ('status', 'category', 'template_language')

@admin.register(WhatsAppMessage)
class WhatsAppMessageAdmin(admin.ModelAdmin):
    list_display = ('id_message', 'phone_number', 'template_name', 'status', 'sent_at')
    search_fields = ('phone_number', 'template_name')
    list_filter = ('status',)
    readonly_fields = ('cost_dzd', 'sent_at', 'delivered_at', 'read_at', 'created_at')
