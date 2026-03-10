"""
accounts/signals.py
Smart Local Platform — Groupe 1
Signaux Django : audit automatique des connexions dans HistoriqueConnexion
"""

from django.contrib.auth.signals import user_logged_in, user_login_failed
from django.dispatch import receiver

from .models import HistoriqueConnexion


def _get_client_ip(request):
    """Extrait l'adresse IP du client depuis la requête."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', '0.0.0.0')


@receiver(user_logged_in)
def log_connexion_reussie(sender, request, user, **kwargs):
    """Crée une entrée HistoriqueConnexion quand un utilisateur se connecte avec succès."""
    HistoriqueConnexion.objects.create(
        utilisateur=user,
        ip_adresse=_get_client_ip(request),
        succes=True,
    )


@receiver(user_login_failed)
def log_connexion_echouee(sender, credentials, request, **kwargs):
    """Crée une entrée HistoriqueConnexion pour une tentative de connexion échouée."""
    # Tenter de trouver l'utilisateur par email
    from .models import Utilisateur
    user = None
    email = credentials.get('email') or credentials.get('username')
    if email:
        try:
            user = Utilisateur.objects.get(email=email)
        except Utilisateur.DoesNotExist:
            pass

    ip = _get_client_ip(request) if request else '0.0.0.0'

    HistoriqueConnexion.objects.create(
        utilisateur=user,
        ip_adresse=ip,
        succes=False,
    )
