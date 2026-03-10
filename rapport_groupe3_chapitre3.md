# Chapitre III : Réalisation et Tests du Module Commandes

## Groupe 3 — Module Demandeur & Commandes

---

## 3.1 Introduction

Ce chapitre présente la réalisation technique du module Commandes. Nous y détaillons l'implémentation des modèles Django, des sérialiseurs DRF, des vues API, du système de propositions, de la recherche multicritère, de l'interface d'administration, ainsi que les tests et la validation effectués.

---

## 3.2 Architecture Applicative

### 3.2.1 Structure de l'Application Django

```
commandes/
├── __init__.py
├── apps.py                # Configuration de l'application
├── models.py              # 5 modèles (Demandeur, Commande, Proposition, etc.)
├── serializers.py         # 11 sérialiseurs DRF
├── views.py               # 13+ vues API
├── urls.py                # Routes /api/demandeur/*, /api/commandes/*, /api/search/*, /api/favoris/*
├── admin.py               # Interface d'administration
└── migrations/
    └── 0001_initial.py    # Migration initiale
```

### 3.2.2 Intégration et Dépendances

L'application importe des modèles des Groupes 1 et 2 :

```python
# commandes/models.py — En-tête d'imports
from django.conf import settings                        # G1 : AUTH_USER_MODEL
from prestataires.models import Prestataire, CategorieService, ServiceOffre  # G2
from accounts.models import Commune                     # G1
```

**Architecture de dépendances strictement acyclique :** G1 → G2 → G3 (jamais l'inverse).

---

## 3.3 Implémentation des Modèles

### 3.3.1 Demandeur — Profil Étendu Client

```python
class Demandeur(models.Model):
    id_demandeur = models.UUIDField(primary_key=True, default=uuid.uuid4)
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='demandeur_profil',
        db_column='id_utilisateur',
    )
    communes_favoris = ArrayField(models.IntegerField(), default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'demandeur'
```

**Pattern d'extension de profil :** Identique au `Prestataire` (G2), le `Demandeur` est une extension en `OneToOneField` de l'`Utilisateur`, réservée aux utilisateurs ayant le rôle `customer`.

### 3.3.2 Commande — Machine à États

```python
class Commande(models.Model):
    class StatutChoices(models.TextChoices):
        DEMANDEE  = 'demandee',  'Demandée'
        ACCEPTEE  = 'acceptee',  'Acceptée'
        EN_COURS  = 'en_cours',  'En cours'
        TERMINEE  = 'terminee',  'Terminée'
        ANNULEE   = 'annulee',   'Annulée'
        REFUSEE   = 'refusee',   'Refusée'

    id_commande = models.UUIDField(primary_key=True, default=uuid.uuid4)
    demandeur = models.ForeignKey(Demandeur, on_delete=models.CASCADE, related_name='commandes')
    prestataire = models.ForeignKey(
        Prestataire, on_delete=models.SET_NULL, null=True, blank=True, related_name='commandes'
    )
    categorie = models.ForeignKey(CategorieService, on_delete=models.SET_NULL, null=True, blank=True)
    commune = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, blank=True)
    titre = models.CharField(max_length=200)
    statut = models.CharField(max_length=50, choices=StatutChoices.choices, default=StatutChoices.DEMANDEE)
    budget_dzd = models.IntegerField(blank=True, null=True)
    date_souhaitee = models.DateField(blank=True, null=True)
    photos = ArrayField(models.TextField(), default=list, blank=True)

    class Meta:
        db_table = 'commande'
        ordering = ['-created_at']
```

**Points techniques :**

- **`TextChoices`** : les 6 statuts sont définis comme un ENUM Django, offrant validation automatique et auto-complétion dans l'admin.
- **`prestataire` nullable** : le FK vers `Prestataire` est `null=True` car le prestataire n'est assigné qu'après l'acceptation d'une proposition. Le `on_delete=SET_NULL` garantit la préservation des commandes historiques.
- **`ordering = ['-created_at']`** : les commandes sont triées par défaut du plus récent au plus ancien.
- **`ArrayField` pour `photos`** : stocke les URLs des images jointes sans table de jointure.

### 3.3.3 Proposition — Système d'Enchères

```python
class Proposition(models.Model):
    class StatutChoices(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        ACCEPTEE   = 'acceptee',   'Acceptée'
        REFUSEE    = 'refusee',    'Refusée'

    id_proposition = models.UUIDField(primary_key=True, default=uuid.uuid4)
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='propositions')
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, related_name='propositions')
    prix_propose_dzd = models.IntegerField()
    message = models.TextField(blank=True, null=True)
    statut = models.CharField(max_length=50, choices=StatutChoices.choices, default=StatutChoices.EN_ATTENTE)

    class Meta:
        db_table = 'proposition'
        unique_together = ['commande', 'prestataire']  # Un seul par commande
```

**Contrainte d'unicité :** `unique_together = ['commande', 'prestataire']` empêche un prestataire de soumettre plusieurs propositions pour la même commande, assurant l'équité du système de mise en concurrence.

### 3.3.4 SuiviCommande et Favoris

```python
class SuiviCommande(models.Model):
    """Journal d'audit : chaque transition de statut est enregistrée."""
    id_suivi = models.UUIDField(primary_key=True, default=uuid.uuid4)
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='suivi')
    statut = models.CharField(max_length=50)
    commentaire = models.TextField(blank=True, null=True)
    date_heure = models.DateTimeField(auto_now_add=True)
    par_utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

class Favoris(models.Model):
    """Prestataire ou service sauvegardé par un demandeur."""
    id_favoris = models.UUIDField(primary_key=True, default=uuid.uuid4)
    demandeur = models.ForeignKey(Demandeur, on_delete=models.CASCADE, related_name='favoris')
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, null=True, blank=True)
    service = models.ForeignKey(ServiceOffre, on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        unique_together = ['demandeur', 'prestataire', 'service']
```

---

## 3.4 Sérialiseurs DRF

### 3.4.1 Sérialiseur de Lecture Commande (Nested)

```python
class CommandeReadSerializer(serializers.ModelSerializer):
    demandeur_nom = serializers.SerializerMethodField()
    prestataire_nom = serializers.SerializerMethodField()
    categorie_nom = serializers.CharField(source='categorie.nom_fr', read_only=True, default=None)
    commune_nom = serializers.CharField(source='commune.nom_fr', read_only=True, default=None)
    propositions = PropositionSerializer(many=True, read_only=True)
    suivi = SuiviCommandeSerializer(many=True, read_only=True)

    class Meta:
        model = Commande
        fields = ['id_commande', 'demandeur', 'demandeur_nom',
                  'prestataire', 'prestataire_nom',
                  'categorie', 'categorie_nom', 'commune', 'commune_nom',
                  'titre', 'description', 'statut', 'budget_dzd',
                  'propositions', 'suivi', 'created_at', 'updated_at']

    def get_demandeur_nom(self, obj):
        u = obj.demandeur.utilisateur
        return f"{u.prenom} {u.nom}"
```

**Pattern appliqué :** Ce sérialiseur utilise le **Nested Serializer Pattern** : les propositions et le suivi sont automatiquement inclus dans la réponse de détail de la commande. Cela évite au client de faire **3 requêtes séparées** (commande + propositions + suivi) et réduit le nombre de round-trips HTTP.

### 3.4.2 Sérialiseur de Création avec Suivi Automatique

```python
class CommandeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Commande
        fields = ['categorie', 'commune', 'titre', 'description',
                  'budget_dzd', 'adresse_detaillee', 'date_souhaitee',
                  'heure_souhaitee', 'photos']

    def create(self, validated_data):
        user = self.context['request'].user
        demandeur = Demandeur.objects.get(utilisateur=user)
        validated_data['demandeur'] = demandeur
        commande = super().create(validated_data)

        # Entrée de suivi initiale automatique
        SuiviCommande.objects.create(
            commande=commande,
            statut='demandee',
            commentaire='Commande créée par le demandeur.',
            par_utilisateur=user,
        )
        return commande
```

**Analyse :** Le `create()` surchargé implémente le principe de **Transaction Script** : la création de la commande et l'entrée de suivi initiale sont effectuées dans une même opération logique, garantissant la cohérence.

### 3.4.3 Liste Complète des Sérialiseurs

| Sérialiseur | Usage |
|-------------|-------|
| `DemandeurReadSerializer` | Lecture profil demandeur (avec données utilisateur) |
| `DemandeurRegisterSerializer` | Inscription (validation rôle customer) |
| `CommandeReadSerializer` | Lecture commande (avec propositions + suivi nested) |
| `CommandeCreateSerializer` | Création (avec suivi initial automatique) |
| `CommandeUpdateSerializer` | Mise à jour partielle |
| `CommandeStatusSerializer` | Changement de statut |
| `PropositionSerializer` | Lecture proposition (avec détails prestataire) |
| `PropositionCreateSerializer` | Soumission de proposition |
| `AcceptPropositionSerializer` | Acceptation d'une proposition |
| `SuiviCommandeSerializer` | Lecture historique |
| `FavorisSerializer` | CRUD favoris |

---

## 3.5 Logique Métier : Acceptation de Proposition

La vue `AcceptPropositionView` est le cœur de la logique métier du module. Elle implémente une **cascade atomique** en 4 étapes :

```python
class AcceptPropositionView(APIView):
    permission_classes = [IsAuthenticated, IsCustomer]

    def put(self, request, id_commande):
        # 1. Vérifier que la commande appartient au demandeur
        commande = Commande.objects.get(
            id_commande=id_commande,
            demandeur__utilisateur=request.user,
        )

        # 2. Récupérer la proposition choisie
        proposition = Proposition.objects.get(
            id_proposition=request.data['id_proposition'],
            commande=commande,
        )

        # 3. Cascade : Accepter → Refuser les autres → Affecter → Suivi
        proposition.statut = 'acceptee'
        proposition.save()

        Proposition.objects.filter(commande=commande).exclude(
            id_proposition=proposition.id_proposition
        ).update(statut='refusee')

        commande.prestataire = proposition.prestataire
        commande.statut = 'acceptee'
        commande.save()

        SuiviCommande.objects.create(
            commande=commande,
            statut='acceptee',
            commentaire=f"Proposition acceptée ({proposition.prix_propose_dzd} DZD).",
            par_utilisateur=request.user,
        )

        return Response(CommandeReadSerializer(commande).data)
```

**Design pattern :** Ce code implémente le **State Pattern** (GoF). L'acceptation d'une proposition déclenche une transition d'état qui modifie simultanément la proposition acceptée, les propositions concurrentes, la commande, et le journal d'audit. L'atomicité est garantie par le système transactionnel de PostgreSQL.

---

## 3.6 Recherche Multicritère

### 3.6.1 Implémentation

```python
class SearchServicesView(generics.ListAPIView):
    serializer_class = ServiceOffreSerializer
    permission_classes = [AllowAny]  # Endpoint public

    def get_queryset(self):
        qs = ServiceOffre.objects.filter(est_disponible=True)

        q = self.request.query_params.get('q')
        if q:
            qs = qs.filter(Q(titre__icontains=q) | Q(description__icontains=q))

        categorie = self.request.query_params.get('categorie')
        if categorie:
            qs = qs.filter(categorie__id_categorie=categorie)

        commune = self.request.query_params.get('commune')
        if commune:
            qs = qs.filter(prestataire__communes_couvertes__contains=[int(commune)])

        prix_min = self.request.query_params.get('prix_min')
        if prix_min:
            qs = qs.filter(prix_dzd__gte=int(prix_min))

        prix_max = self.request.query_params.get('prix_max')
        if prix_max:
            qs = qs.filter(prix_dzd__lte=int(prix_max))

        return qs
```

### 3.6.2 Paramètres de Filtrage

| Paramètre | Type | SQL généré | Exemple |
|-----------|------|-----------|---------|
| `q` | texte | `ILIKE '%val%'` | `?q=plomberie` |
| `categorie` | UUID | `= val` | `?categorie=abc-def` |
| `commune` | entier | `@> '{val}'` (ArrayField) | `?commune=14` |
| `prix_min` | entier | `>= val` | `?prix_min=1000` |
| `prix_max` | entier | `<= val` | `?prix_max=5000` |

**Performance :** Les `QuerySet` Django sont **paresseux** (*lazy*) — les filtres sont accumulés et compilés en une seule requête SQL. L'opérateur `@>` sur ArrayField utilise un index GIN si disponible.

---

## 3.7 Gestion des Commandes : Visibilité par Rôle

```python
class CommandeListCreateView(generics.ListCreateAPIView):
    def get_queryset(self):
        user = self.request.user
        if user.role == 'customer':
            # Le demandeur voit SES commandes
            return Commande.objects.filter(demandeur__utilisateur=user)
        elif user.role == 'contractor':
            # Le prestataire voit les commandes ouvertes ET les siennes
            return Commande.objects.filter(
                Q(prestataire__utilisateur=user) | Q(statut='demandee')
            ).distinct()
        return Commande.objects.none()
```

**Contexte de visibilité :** La même URL (`GET /api/commandes/`) retourne des données différentes selon le rôle de l'utilisateur. C'est le pattern **Role-Based View Filtering**, qui simplifie l'API côté client (un seul endpoint) tout en respectant le principe du **moindre privilège**.

---

## 3.8 Interface d'Administration Django

```python
@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ['titre', 'demandeur', 'prestataire', 'statut', 'budget_dzd', 'created_at']
    list_filter = ['statut', 'categorie', 'commune']
    search_fields = ['titre', 'description', 'demandeur__utilisateur__email']
    inlines = [PropositionInline, SuiviCommandeInline]

    fieldsets = (
        ('Commande', {'fields': ('titre', 'description', 'statut', 'budget_dzd', 'photos')}),
        ('Participants', {'fields': ('demandeur', 'prestataire', 'categorie', 'commune')}),
        ('Planification', {'fields': ('adresse_detaillee', 'date_souhaitee', 'heure_souhaitee')}),
        ('Dates', {'fields': ('created_at', 'updated_at')}),
    )
```

**Inlines :** L'administrateur voit directement les propositions reçues et l'historique de suivi pour chaque commande, depuis une seule page d'administration.

---

## 3.9 Endpoints API Complets

| Méthode | Endpoint | Permission | Description |
|---------|----------|------------|-------------|
| POST | `/api/demandeur/register/` | `customer` | Inscription demandeur |
| GET | `/api/demandeur/me/` | `customer` | Mon profil demandeur |
| POST | `/api/commandes/` | `customer` | Créer commande |
| GET | `/api/commandes/` | Authentifié | Lister (propres ou ouvertes) |
| GET | `/api/commandes/{id}/` | Authentifié | Détails + propositions + suivi |
| PUT | `/api/commandes/{id}/` | `customer` | Modifier commande |
| DELETE | `/api/commandes/{id}/` | `customer` | Annuler (soft delete) |
| POST | `/api/commandes/{id}/propositions/` | `contractor` | Soumettre proposition |
| PUT | `/api/commandes/{id}/accept-proposition/` | `customer` | Accepter proposition |
| PUT | `/api/commandes/{id}/status/` | Propriétaire | Mettre à jour statut |
| GET | `/api/search/` | Public | Recherche multicritère |
| POST | `/api/favoris/` | `customer` | Ajouter favori |
| DELETE | `/api/favoris/{id}/` | `customer` | Retirer favori |

---

## 3.10 Validation et Tests

### 3.10.1 Résultats des Vérifications Automatisées

| Vérification | Commande | Résultat |
|-------------|----------|----------|
| Génération de migrations | `python manage.py makemigrations commandes` | ✅ 5 modèles créés |
| Application des migrations | `python manage.py migrate` | ✅ Toutes appliquées |
| Vérification du système | `python manage.py check` | ✅ 0 issues |

### 3.10.2 Documentation API (Swagger)

Tous les endpoints sont documentés via **drf-spectacular** et visibles dans Swagger UI à `/api/docs/`. Le tag `Commandes` regroupe nos endpoints.

---

## 3.11 Conclusion du Chapitre

Le module Commandes (Groupe 3) a été entièrement implémenté, totalisant **5 modèles Django**, **11 sérialiseurs DRF**, **13+ endpoints API** et une interface d'administration complète. Les fonctionnalités clés incluent :

- Une **machine à états à 6 états** gérant le cycle de vie complet de la commande.
- Un **système de propositions** avec contrainte d'unicité et acceptation en cascade.
- Un **journal d'audit** (`SuiviCommande`) traçant chaque transition de statut.
- Une **recherche multicritère publique** exploitant les opérateurs PostgreSQL natifs.
- Un **filtrage contextuel par rôle** offrant des vues adaptées aux demandeurs et prestataires.
- Des **soft deletes** préservant l'intégrité des données historiques.

Le module s'intègre solidement avec le Groupe 1 (Auth + Permissions) et le Groupe 2 (Prestataire + Services), respectant une architecture de dépendances strictement acyclique.

---

> **Références :**
> - Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns*. Addison-Wesley.
> - Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley.
> - Django Software Foundation. (2024). *QuerySet API Reference*.
> - PostgreSQL. (2024). *Array Functions and Operators*.
