# Chapitre III : Réalisation et Tests du Module Prestataire

## Groupe 2 — Module Prestataire (Service Provider)

---

## 3.1 Introduction

Ce chapitre présente la réalisation technique du module Prestataire. Nous y détaillons l'implémentation des modèles Django, des sérialiseurs DRF, des vues API, du système de permissions, de l'interface d'administration, ainsi que les tests et la validation effectués.

---

## 3.2 Architecture Applicative

### 3.2.1 Structure de l'Application Django

```
prestataires/
├── __init__.py
├── apps.py               # Configuration de l'application
├── models.py              # 5 modèles (CategorieService, Prestataire, etc.)
├── serializers.py         # 8 sérialiseurs DRF
├── views.py               # 12+ vues API
├── urls.py                # Routes /api/prestataire/*
├── urls_admin.py          # Routes /api/admin/prestataires/*
├── admin.py               # Interface d'administration
└── migrations/
    └── 0001_initial.py    # Migration initiale
```

### 3.2.2 Intégration dans le Projet

L'application est enregistrée dans `config/settings.py` :

```python
INSTALLED_APPS = [
    # ...
    'django.contrib.postgres',  # Pour ArrayField
    'prestataires',
]
```

Les URLs sont montées dans `config/urls.py` :

```python
urlpatterns = [
    path('api/prestataire/', include('prestataires.urls')),
    path('api/admin/prestataires/', include('prestataires.urls_admin')),
]
```

---

## 3.3 Implémentation des Modèles

### 3.3.1 CategorieService — Catalogue Trilingue

```python
class CategorieService(models.Model):
    id_categorie = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom_fr = models.CharField(max_length=100)
    nom_ar = models.CharField(max_length=100)
    nom_en = models.CharField(max_length=100)
    icone = models.CharField(max_length=50, default='wrench')
    est_actif = models.BooleanField(default=True)

    class Meta:
        db_table = 'categorie_service'
```

**Choix de conception :** Les trois champs linguistiques (`nom_fr`, `nom_ar`, `nom_en`) sont stockés directement dans le modèle plutôt que dans une table de traduction séparée. Ce choix privilégie la **simplicité de requête** (pas de jointure) et la **performance** pour un nombre limité de langues.

### 3.3.2 Prestataire — Profil Étendu avec ArrayField

```python
from django.contrib.postgres.fields import ArrayField

class Prestataire(models.Model):
    id_prestataire = models.UUIDField(primary_key=True, default=uuid.uuid4)
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='prestataire_profil',
        db_column='id_utilisateur',
    )
    nom_entreprise = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    experience_annees = models.IntegerField(default=0)
    est_verifie = models.BooleanField(default=False)
    taux_reponse_minutes = models.IntegerField(blank=True, null=True)
    certifications = ArrayField(models.TextField(), default=list, blank=True)
    communes_couvertes = ArrayField(models.IntegerField(), default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

**Points techniques :**

- **`OneToOneField`** : chaque prestataire est lié à **exactement un** utilisateur. Le `related_name='prestataire_profil'` permet d'accéder au profil via `user.prestataire_profil`. C'est le pattern d'**extension de profil** recommandé par Django.
- **`ArrayField`** : type natif PostgreSQL `TEXT[]` et `INTEGER[]` via `django.contrib.postgres.fields`. L'opérateur `__contains` génère la requête SQL `@>` pour le filtrage.
- **`db_column='id_utilisateur'`** : assure la cohérence avec le `schema.sql` partagé entre les groupes.
- **`on_delete=CASCADE`** : la suppression d'un utilisateur entraîne la suppression de son profil prestataire.

### 3.3.3 ServiceOffre, Disponibilite, DocumentPrestataire

```python
class ServiceOffre(models.Model):
    id_offre = models.UUIDField(primary_key=True, default=uuid.uuid4)
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, related_name='services')
    categorie = models.ForeignKey(CategorieService, on_delete=models.CASCADE, related_name='services')
    titre = models.CharField(max_length=200)
    prix_dzd = models.IntegerField()
    duree_estimee_minutes = models.IntegerField(blank=True, null=True)
    est_disponible = models.BooleanField(default=True)

class Disponibilite(models.Model):
    JOURS = [(0, 'Lundi'), (1, 'Mardi'), ..., (6, 'Dimanche')]
    id_dispo = models.UUIDField(primary_key=True, default=uuid.uuid4)
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, related_name='disponibilites')
    jour_semaine = models.IntegerField(choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    est_disponible = models.BooleanField(default=True)

class DocumentPrestataire(models.Model):
    TYPE_CHOICES = [('carte_identite', "Carte d'identité"), ('diplome', 'Diplôme'), ('certificat', 'Certificat')]
    id_document = models.UUIDField(primary_key=True, default=uuid.uuid4)
    prestataire = models.ForeignKey(Prestataire, on_delete=models.CASCADE, related_name='documents')
    type_document = models.CharField(max_length=50, choices=TYPE_CHOICES)
    fichier_url = models.CharField(max_length=500)
    est_verifie = models.BooleanField(default=False)
```

---

## 3.4 Sérialiseurs DRF

### 3.4.1 Sérialiseur d'Inscription avec Validation du Rôle

```python
class PrestataireRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prestataire
        fields = ['nom_entreprise', 'description', 'experience_annees',
                  'certifications', 'communes_couvertes']

    def validate(self, attrs):
        user = self.context['request'].user
        if user.role != 'contractor':
            raise serializers.ValidationError(
                "Seuls les utilisateurs avec le rôle 'contractor' peuvent s'inscrire."
            )
        if Prestataire.objects.filter(utilisateur=user).exists():
            raise serializers.ValidationError("Vous êtes déjà inscrit comme prestataire.")
        return attrs

    def create(self, validated_data):
        validated_data['utilisateur'] = self.context['request'].user
        return super().create(validated_data)
```

**Analyse :** La validation au niveau du sérialiseur constitue une **double couche de sécurité** : la permission `IsContractor` vérifie le rôle au niveau de la vue, puis le sérialiseur re-vérifie et contrôle l'unicité. Cette approche de **Defense in Depth** est conforme aux bonnes pratiques de sécurité applicative.

### 3.4.2 Sérialiseur de Lecture avec Données Utilisateur

```python
class PrestaireReadSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='utilisateur.email', read_only=True)
    nom = serializers.CharField(source='utilisateur.nom', read_only=True)
    prenom = serializers.CharField(source='utilisateur.prenom', read_only=True)
    telephone = serializers.CharField(source='utilisateur.telephone', read_only=True)

    class Meta:
        model = Prestataire
        fields = ['id_prestataire', 'email', 'nom', 'prenom', 'telephone',
                  'nom_entreprise', 'description', 'experience_annees',
                  'est_verifie', 'taux_reponse_minutes',
                  'certifications', 'communes_couvertes', 'created_at', 'updated_at']
```

**Pattern :** Ce sérialiseur utilise les **champs source** (`source='utilisateur.email'`) pour **aplatir** (*flatten*) les données de deux modèles (Prestataire + Utilisateur) dans une réponse API unique, évitant au client de faire deux requêtes. C'est le pattern **DTO** (*Data Transfer Object*).

### 3.4.3 Liste Complète des Sérialiseurs

| Sérialiseur | Modèle | Usage |
|-------------|--------|-------|
| `CategorieServiceSerializer` | CategorieService | Lecture/écriture catégories |
| `PrestaireReadSerializer` | Prestataire | Lecture complète (avec utilisateur) |
| `PrestataireRegisterSerializer` | Prestataire | Inscription (validation rôle) |
| `PrestataireUpdateSerializer` | Prestataire | Mise à jour profil |
| `ServiceOffreSerializer` | ServiceOffre | CRUD services |
| `DisponibiliteSerializer` | Disponibilite | CRUD disponibilités |
| `DocumentPrestataireSerializer` | DocumentPrestataire | Upload documents |
| `PrestataireVerifySerializer` | Prestataire | Vérification admin |

---

## 3.5 Endpoints API

### 3.5.1 Vue d'Inscription Prestataire

```python
class PrestataireRegisterView(generics.CreateAPIView):
    serializer_class = PrestataireRegisterSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        prestataire = serializer.save()
        return Response(
            PrestaireReadSerializer(prestataire).data,
            status=status.HTTP_201_CREATED,
        )
```

### 3.5.2 Vue de Gestion des Disponibilités (Remplacement)

```python
class DisponibiliteSetView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def put(self, request):
        prestataire = Prestataire.objects.get(utilisateur=request.user)
        # Supprimer les anciens créneaux
        Disponibilite.objects.filter(prestataire=prestataire).delete()
        # Créer les nouveaux créneaux
        slots = request.data if isinstance(request.data, list) else [request.data]
        created = []
        for slot_data in slots:
            serializer = DisponibiliteSerializer(data=slot_data)
            serializer.is_valid(raise_exception=True)
            dispo = Disponibilite.objects.create(
                prestataire=prestataire, **serializer.validated_data
            )
            created.append(dispo)
        return Response(DisponibiliteSerializer(created, many=True).data)
```

**Choix de conception :** La gestion des disponibilités utilise une approche **remplacement total** (*upsert all*) : chaque appel `PUT` supprime tous les créneaux existants et les remplace par la nouvelle liste envoyée. Cette approche simplifie la logique côté client (pas besoin de gérer les IDs de créneaux individuels) et garantit la cohérence.

### 3.5.3 Table Complète des Endpoints

| Méthode | Endpoint | Permission | Description |
|---------|----------|------------|-------------|
| GET | `/api/prestataire/categories/` | Public | Catégories actives |
| POST | `/api/prestataire/register/` | `contractor` | Créer profil |
| GET | `/api/prestataire/me/` | `contractor` | Mon profil |
| PUT | `/api/prestataire/me/` | `contractor` | Modifier profil |
| POST | `/api/prestataire/services/` | `contractor` | Ajouter service |
| GET | `/api/prestataire/services/` | `contractor` | Lister mes services |
| PUT | `/api/prestataire/services/{id}/` | `contractor` | Modifier service |
| DELETE | `/api/prestataire/services/{id}/` | `contractor` | Supprimer service |
| GET | `/api/prestataire/availability/` | `contractor` | Mes disponibilités |
| PUT | `/api/prestataire/availability/set/` | `contractor` | Définir disponibilités |
| POST | `/api/prestataire/documents/` | `contractor` | Soumettre document |
| GET | `/api/prestataire/verif-status/` | `contractor` | Statut vérification |
| GET | `/api/admin/prestataires/` | `admin` | Liste prestataires |
| PUT | `/api/admin/prestataires/{id}/verify/` | `admin` | Vérifier prestataire |

---

## 3.6 Interface d'Administration Django

L'interface d'administration Django est personnalisée avec des **inlines** pour afficher les entités liées directement dans le formulaire prestataire :

```python
@admin.register(Prestataire)
class PrestataireAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'nom_entreprise', 'experience_annees', 'est_verifie', 'created_at']
    list_filter = ['est_verifie', 'experience_annees']
    search_fields = ['utilisateur__email', 'utilisateur__nom', 'nom_entreprise']
    inlines = [ServiceOffreInline, DisponibiliteInline, DocumentPrestataireInline]

    fieldsets = (
        ('Utilisateur', {'fields': ('utilisateur',)}),
        ('Informations Professionnelles', {
            'fields': ('nom_entreprise', 'description', 'experience_annees',
                       'taux_reponse_minutes', 'certifications', 'communes_couvertes'),
        }),
        ('Vérification', {'fields': ('est_verifie',)}),
        ('Dates', {'fields': ('created_at', 'updated_at')}),
    )
```

**Avantages des inlines :** L'administrateur peut visualiser et modifier les services, disponibilités et documents d'un prestataire **depuis une seule page**, sans naviguer entre plusieurs formulaires.

---

## 3.7 Permissions et Sécurité

### 3.7.1 Couches de Sécurité

```mermaid
graph TB
    REQ["Requête HTTP"] --> JWT["1. JWT Authentication"]
    JWT --> PERM["2. Permission DRF (IsContractor)"]
    PERM --> SERIAL["3. Validation Sérialiseur"]
    SERIAL --> DB["4. Contraintes BD (UNIQUE, FK)"]

    style JWT fill:#FF9800,color:#fff
    style PERM fill:#4CAF50,color:#fff
    style SERIAL fill:#2196F3,color:#fff
    style DB fill:#9C27B0,color:#fff
```

| Couche | Mécanisme | Rôle |
|--------|-----------|------|
| 1. Authentification | JWT (SimpleJWT) | Vérifie l'identité |
| 2. Autorisation | `IsContractor` / `IsAdminRole` | Vérifie le rôle |
| 3. Validation | Sérialiseur DRF | Vérifie les données + logique métier |
| 4. Intégrité | Contraintes PostgreSQL | Dernière barrière (FK, UNIQUE) |

---

## 3.8 Données Initiales (Seed Data)

8 catégories de services prédéfinies sont insérées dans le `schema.sql` :

| Catégorie (FR) | Catégorie (AR) | Catégorie (EN) | Icône |
|----------------|----------------|----------------|-------|
| Plomberie | سباكة | Plumbing | droplet |
| Électricité | كهرباء | Electrical | zap |
| Peinture | طلاء | Painting | paintbrush |
| Menuiserie | نجارة | Carpentry | hammer |
| Climatisation | تكييف | Air Conditioning | thermometer |
| Nettoyage | تنظيف | Cleaning | sparkles |
| Jardinage | بستنة | Gardening | flower |
| Cours à domicile | دروس في المنزل | Home Tutoring | book |

---

## 3.9 Validation et Tests

### 3.9.1 Résultats des Vérifications Automatisées

| Vérification | Commande | Résultat |
|-------------|----------|----------|
| Génération de migrations | `python manage.py makemigrations prestataires` | ✅ 5 modèles créés |
| Application des migrations | `python manage.py migrate` | ✅ Toutes appliquées |
| Vérification du système | `python manage.py check` | ✅ 0 issues |

### 3.9.2 Documentation API (Swagger)

Tous les endpoints sont automatiquement documentés via **drf-spectacular** et visibles dans l'interface Swagger à `/api/docs/`. Le tag `Prestataire` regroupe tous nos endpoints.

---

## 3.10 Conclusion du Chapitre

Le module Prestataire (Groupe 2) a été entièrement implémenté, totalisant **5 modèles Django**, **8 sérialiseurs DRF**, **14 endpoints API** et une interface d'administration complète avec inlines. Les fonctionnalités clés incluent :

- Un système d'**extension de profil** via `OneToOneField`, conforme aux bonnes pratiques Django.
- L'exploitation des **ArrayField PostgreSQL** pour les certifications et zones couvertes.
- Un **workflow de vérification admin** en deux étapes (soumission → validation).
- Une **sécurité multicouche** (JWT → Permission → Sérialiseur → BD).

Le module s'intègre proprement avec le Groupe 1 (Auth + Permissions) et expose les données nécessaires au Groupe 3 (Commandes) via des clés étrangères et des sérialiseurs imbriqués.

---

> **Références :**
> - Django Software Foundation. (2024). *Custom User Model & Profile Extension*.
> - PostgreSQL. (2024). *Array Types and Operators*.
> - Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns*. Addison-Wesley.
