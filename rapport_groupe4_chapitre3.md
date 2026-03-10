# Chapitre 3 : Réalisation, Implémentation Logicielle et Tests — Module Avis & Feedback

## 3.1 Implémentation Back-End (Django / DRF)

L'ossature de la réalisation se scinde en quatre fichiers piliers (Modèles, Sérialiseurs, Vues et Permissions). 

### 1.1 Modèles et Contraintes (models.py)

Les tables et contraintes sont implémentées au sein de l'application existante `commandes` afin d'exploiter les ponts naturels avec le statut (`statut`) d'une `Commande`. 

```python
# Extrait du modèle Avis (commandes/models.py)
class Avis(models.Model):
    # ... relations vers Commande et Utilisateur ...
    note = models.IntegerField()
    commentaire = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'avis'
        unique_together = ['commande', 'id_auteur']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(note__gte=1, note__lte=5),
                name='avis_note_range',
            ),
        ]

    def clean(self):
        # Sécurité : Pas d'avis sans commande officiellement finie
        from django.core.exceptions import ValidationError
        if self.commande.statut != 'terminee':
            raise ValidationError("Les avis ne s'appliquent qu'aux commandes terminées.")
```

### 1.2 Permissions DRF Personnalisées (permissions.py)

Trois nouvelles classes encadrent strictement les niveaux de privilèges métiers pour ce module.

1. **`IsReviewOwner`** : Restreint l'édition/suppression à l'ID de l'auteur d'origine.
2. **`CanEditReview`** : Bloque l'altération d'un aval au-delà de 7 jours (Time-Based security).
3. **`CanRespondToReview`** : Alloue la variable d'édition d'une réponse (le fameux droit de réponse) de manière exclusive au prestataire de la `Commande` liée.

### 1.3 Endpoints API (views.py)

Un total de 13 routes ont été raccordées, ventilant les usages côté client, artisan (prestataire) et administrateur système.

| Endpoint (Méthode) | URL (`/api/...`) | Rôle Utilisateur | Fonctionnalité |
| :--- | :--- | :--- | :--- |
| **POST** | `/avis/creer/` | `Customer` | Publier son avis final (1 par transaction) |
| **GET, PUT** | `/avis/{id}/` | `Customer` | Consulter / Éditer un avis (fenêtre 7j) |
| **GET** | `/avis/prestataire/{id}/`| `Public` | Lire les revues (verifiées) du prestataire |
| **POST, PUT** | `/avis/{id}/reponse/` | `Contractor` | Répondre de manière consigne et unique |
| **GET** | `/prestataire/{id}/stats/` | `Public` | Agglomérat de la note moyenne mathématique |
| **POST** | `/avis/{id}/signaler/` | `Authenticated`| Lever le drapeau rouge sur un avis abusif |
| **GET, PUT** | `/admin/avis/signalements/`| `Admin` | Gérer le backlog de la modération |

### 1.4 Mécanisme d'Agrégation (Statistiques en temps réel)

Afin de livrer un profil prestataire instantané, la route `/prestataire/{id}/stats/` convertit dynamiquement le nuage de données en distribution matricielle sans rechargement de lourdes procédures. L'ORM de Django s'appuie sur Postgres de la façon suivante :

```python
# Agrégation native (commandes/views.py)
stats = Avis.objects.filter(
    id_cible=prestataire.utilisateur,
    est_verifie=True
).aggregate(
    note_moyenne=Avg('note'),
    total_avis=Count('id_avis'),
    note_5=Count('id_avis', filter=Q(note=5)),
    note_4=Count('id_avis', filter=Q(note=4)),
    # ...
)
```

## 3.2 Modération et Zone Administrateur (Django Admin)

L'équipe d'administration système a gagné des tableaux de pilotage sur mesure (`admin.py`) :

1. **Avis Admin** : Suivi avec recherche des avis, couplé à une vue in-line de la `ReponseAvis` du professionnel.
2. **Gestion des Signalements (Actions)** : Implémentation d'une "action admin" automatisée. Un clic sur `"Approuver les signalements (traité, cache l'avis)"` provoque simultanément :
    - La marque de fabrique du nom de l'admin (`traite_par=request.user`).
    - L'incrément de l'horodatage (`traite_le=timezone.now()`).
    - La rétractation publique du commentaire (`avis.est_verifie = False`).

## 3.3 Tests & Validation Techniques 

Le livrable du Groupe 4 a franchi avec succès la barrière de tests techniques fondamentaux :

1. **Migration PostgreSQL `schema.sql`** :
    - Synchronisation d'état complet sans échec de clé de dépendance.
2. **Validateur Automatisé** : `python manage.py check` a retourné le code de qualification vierge (`System check identified no issues (0 silenced)`).
3. **Validation de la contrainte (note range)** : Bloquée nativement grâce à l'implémentation de `condition=models.Q(...)`, rendant toute transaction d'un score abusif comme `note=6` rejetée par le moteur du SGBD.
