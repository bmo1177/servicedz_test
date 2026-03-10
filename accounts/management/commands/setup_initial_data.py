"""
accounts/management/commands/setup_initial_data.py
Smart Local Platform — Groupe 1
Commande de seed : Wilaya/Communes, Superuser admin
"""

from django.core.management.base import BaseCommand
from accounts.models import Wilaya, Commune, Utilisateur, Profil


class Command(BaseCommand):
    help = "Crée les données initiales : wilaya/communes Tiaret et superuser admin."

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("🚀 Initialisation des données..."))

        # ── 2. Wilaya Tiaret (14) ──
        wilaya, created = Wilaya.objects.get_or_create(
            code='14',
            defaults={'nom_ar': 'تيارت', 'nom_fr': 'Tiaret'},
        )
        status = "✅ Créée" if created else "⏭️  Existe déjà"
        self.stdout.write(f"  Wilaya '{wilaya.nom_fr}' (code {wilaya.code}) — {status}")

        # ── 3. Communes ──
        communes_data = [
            {'code': '1401', 'nom_ar': 'تيارت', 'nom_fr': 'Tiaret Centre'},
            {'code': '1402', 'nom_ar': 'سوقر', 'nom_fr': 'Sougueur'},
            {'code': '1403', 'nom_ar': 'فرندة', 'nom_fr': 'Frenda'},
        ]
        for c in communes_data:
            commune, created = Commune.objects.get_or_create(
                code=c['code'],
                wilaya=wilaya,
                defaults=c,
            )
            status = "✅ Créée" if created else "⏭️  Existe déjà"
            self.stdout.write(f"  Commune '{commune.nom_fr}' — {status}")

        # ── 3. Superuser admin ──
        admin_email = 'admin@tiaret.dz'

        if not Utilisateur.objects.filter(email=admin_email).exists():
            admin_user = Utilisateur.objects.create_superuser(
                email=admin_email,
                password='admin123',
                nom='Admin',
                prenom='Système',
                role='admin',
            )
            Profil.objects.create(utilisateur=admin_user)
            self.stdout.write(f"  Superuser '{admin_email}' — ✅ Créé (mdp: admin123)")
        else:
            self.stdout.write(f"  Superuser '{admin_email}' — ⏭️  Existe déjà")

        self.stdout.write(self.style.SUCCESS("\n✅ Données initiales en place !"))
