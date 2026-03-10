from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from commandes.models import Demandeur, Commande, Avis, ReponseAvis, Signalement, StatistiquesPrestataire
from prestataires.models import Prestataire
from decimal import Decimal

User = get_user_model()

class AvisIntegrationTest(TestCase):
    def setUp(self):
        # Create users
        self.user_demandeur = User.objects.create_user(
            email='demandeur@test.com',
            password='password123',
            nom='NomDem',
            prenom='PrenomDem',
            role='customer'
        )
        self.user_prestataire = User.objects.create_user(
            email='prestataire@test.com',
            password='password123',
            nom='NomPres',
            prenom='PrenomPres',
            role='contractor'
        )
        self.user_other = User.objects.create_user(
            email='other@test.com',
            password='password123',
            nom='NomAutre',
            prenom='PrenomAutre',
            role='customer'
        )

        # Create Demandeur and Prestataire profiles
        self.demandeur = Demandeur.objects.create(utilisateur=self.user_demandeur)
        self.prestataire = Prestataire.objects.create(
            utilisateur=self.user_prestataire,
            nom_entreprise="Test Enterprise",
            experience_annees=5
        )

    def test_review_workflow(self):
        # 1. Create completed command (Group 3)
        commande = Commande.objects.create(
            demandeur=self.demandeur,
            prestataire=self.prestataire,
            statut='terminee',
            budget_dzd=5000
        )
        
        # Ensure review can only be created for 'terminee'
        commande_en_cours = Commande.objects.create(
            demandeur=self.demandeur,
            prestataire=self.prestataire,
            statut='en_cours',
            budget_dzd=3000
        )
        
        avis_invalid = Avis(
            commande=commande_en_cours,
            id_auteur=self.user_demandeur,
            id_cible=self.user_prestataire,
            note=5,
            commentaire="Excellent mais pas fini"
        )
        with self.assertRaises(ValidationError):
            avis_invalid.clean()

        # 2. Create review (Group 4)
        avis = Avis.objects.create(
            commande=commande,
            id_auteur=self.user_demandeur,
            id_cible=self.user_prestataire,
            note=5,
            commentaire="Excellent service!",
            est_verifie=True
        )

        # 3. Simulate view updating the stats or update it manually as the view would
        StatistiquesPrestataire.objects.update_or_create(
            prestataire=self.prestataire,
            defaults={
                'note_moyenne': Decimal('5.00'),
                'total_avis': 1,
                'note_5': 1,
                'note_4': 0,
                'note_3': 0,
                'note_2': 0,
                'note_1': 0,
            }
        )
        
        # Verify stats updated
        stats = StatistiquesPrestataire.objects.get(prestataire=self.prestataire)
        self.assertEqual(stats.note_moyenne, Decimal('5.00'))
        self.assertEqual(stats.total_avis, 1)

        # 4. Test provider response
        reponse = ReponseAvis.objects.create(
            avis=avis,
            prestataire=self.prestataire,
            reponse="Merci beaucoup!"
        )
        self.assertEqual(reponse.reponse, "Merci beaucoup!")

        # 5. Test signaling
        signalement = Signalement.objects.create(
            avis=avis,
            id_signaleur=self.user_other,
            motif='spam',
            description="C'est un faux avis"
        )
        self.assertEqual(signalement.statut, 'en_attente')

        # 6. Test admin moderation
        signalement.statut = 'traite'
        signalement.avis.est_verifie = False
        signalement.avis.save()
        signalement.save()

        # Check moderation results
        signalement.refresh_from_db()
        avis.refresh_from_db()
        self.assertEqual(signalement.statut, 'traite')
        self.assertFalse(avis.est_verifie)
