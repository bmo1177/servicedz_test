"""
Hardcoded message templates for Group 10 WhatsApp Integration.
These are fallback/default templates.
"""

WHATSAPP_TEMPLATES = {
    'booking_confirmation': {
        'fr': '''🔔 Confirmation de Réservation

Bonjour {{1}},

Votre réservation pour "{{2}}" a été confirmée.

📅 Date: {{3}}
💰 Prix: {{4}} DZD
📍 Lieu: {{5}}

Merci d'avoir utilisé Tiaret Services!''',
        'ar': '''🔔 تأكيد الحجز

مرحباً {{1}}،

تم تأكيد حجزك لـ "{{2}}".

📅 التاريخ: {{3}}
💰 السعر: {{4}} دج
📍 المكان: {{5}}

شكراً لاستخدامك خدمات تيارت!'''
    },
    'booking_accepted': {
        'fr': '''✅ Réservation Acceptée

Bonjour {{1}},
Votre demande pour "{{2}}" a été acceptée par {{3}}.
Ils vous contacteront bientôt.''',
        'ar': '''✅ تمت الموافقة على الحجز

مرحباً {{1}}،
تم قبول طلبك لـ "{{2}}" من قبل {{3}}.
سيتواصلون معك قريباً.'''
    },
    'booking_completed': {
        'fr': '''🎉 Service Terminé

Bonjour {{1}},
Le service "{{2}}" a été marqué comme terminé.
Veuillez laisser un avis !''',
        'ar': '''🎉 اكتملت الخدمة

مرحباً {{1}}،
تم وضع علامة على الخدمة "{{2}}" كمكتملة.
يرجى ترك تقييم!'''
    },
    'review_reminder': {
        'fr': '''⭐ Tذكير بالتقييم

mرحباً {{1}}،

هل أنت راضٍ عن الخدمة؟ الرجاء تقييم {{2}}.

رابط التقييم: {{3}}

شكراً لك!''' # The prompt actually mixed Arabic/French title for Arabic body, giving priority to prompt text.
    },
    'password_reset': {
        'fr': '''🔐 Réinitialisation du Mot de Passe

Bonjour {{1}},

Votre code de réinitialisation: {{2}}

Ce code expire dans 10 minutes.

Si vous n'avez pas demandé ceci, ignorez ce message.'''
    }
}
