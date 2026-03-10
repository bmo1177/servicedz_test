# Chapitre III : Réalisation, Tests et Perspectives

---

## 3.1 Introduction

Après avoir défini l'architecture conceptuelle du système dans le chapitre précédent, ce troisième chapitre aborde la **réalisation technique** de la plateforme « Smart Local Platform for Service Providers ». Nous y détaillons l'architecture logicielle implémentée côté backend (Django/DRF) et frontend (React), les mécanismes de sécurité mis en œuvre, l'implémentation des modules Prestataire (Groupe 2) et Commandes (Groupe 3), les interfaces utilisateur conçues, ainsi que les défis techniques rencontrés lors du développement collaboratif à 11 groupes. Le chapitre se conclut par un bilan global et les perspectives d'évolution du projet.

---

## 3.2 Architecture Logicielle

### 3.2.1 Architecture de l'API Django

L'API backend a été structurée selon le principe de **modularité applicative** propre à Django. Chaque module fonctionnel correspond à une **application Django** (*app*) autonome, disposant de ses propres modèles, sérialiseurs, vues et URLs :

```
smart_local_platform/
├── config/                     # Configuration principale Django
│   ├── settings.py             # Paramètres (DB, JWT, CORS, etc.)
│   ├── urls.py                 # Routeur principal
│   └── wsgi.py / asgi.py       # Points d'entrée serveur
├── accounts/                   # G1 : Core / Authentification
│   ├── models.py               # Modèle utilisateur personnalisé
│   ├── serializers.py          # Sérialiseurs (inscription, login)
│   ├── views.py                # Vues d'authentification
│   ├── permissions.py          # Permissions basées sur les rôles
│   ├── signals.py              # Audit des connexions
│   └── urls.py                 # Routes /api/auth/*
├── prestataires/               # G2 : Profils prestataires & services
│   ├── models.py               # CategorieService, Prestataire, ServiceOffre, etc.
│   ├── serializers.py          # 8 sérialiseurs CRUD
│   ├── views.py                # 12+ vues API
│   ├── urls.py                 # Routes /api/prestataire/*
│   ├── urls_admin.py           # Routes /api/admin/prestataires/*
│   └── admin.py                # Admin avec inlines
├── commandes/                  # G3 : Demandeurs, commandes, propositions
│   ├── models.py               # Demandeur, Commande, Proposition, Suivi, Favoris
│   ├── serializers.py          # 11 sérialiseurs (workflow complet)
│   ├── views.py                # 13+ vues API
│   ├── urls.py                 # Routes /api/commandes/*, /api/search/*, etc.
│   └── admin.py                # Admin avec inlines
├── reviews/                    # G4 : Avis et notations
├── chat/                       # G5 : Messagerie temps réel
├── ai_engine/                  # G6 : Intelligence artificielle
├── search/                     # G7 : Recherche et filtrage
├── notifications/              # G9 : Notifications
├── administration/             # G10 : Dashboard admin
├── geo/                        # G11 : Wilayas et communes
└── manage.py
```

**Principes architecturaux appliqués :**

- **Séparation des responsabilités** : chaque app encapsule un domaine métier précis, réduisant le couplage inter-modules.
- **Convention over Configuration** : Django impose une structure conventionnelle facilitant l'intégration du travail de 11 groupes distincts.
- **API-First Design** : toutes les fonctionnalités sont exposées via des endpoints REST, permettant une consommation uniforme par le web et le mobile.

### 3.2.2 Architecture du Frontend React

L'application web React suit une architecture organisée en couches :

```
frontend/
├── public/
├── src/
│   ├── api/
│   │   ├── axiosConfig.js      # Instance Axios avec interceptors
│   │   ├── authService.js      # Appels API authentification
│   │   ├── providerService.js  # Appels API prestataires
│   │   └── bookingService.js   # Appels API réservations
│   ├── context/
│   │   └── AuthContext.jsx     # Context API pour état auth global
│   ├── components/
│   │   ├── common/             # Composants réutilisables (Button, Card...)
│   │   ├── layout/             # Header, Footer, Sidebar
│   │   └── features/           # Composants spécifiques par domaine
│   ├── pages/
│   │   ├── HomePage.jsx
│   │   ├── LoginPage.jsx
│   │   ├── ProviderProfile.jsx
│   │   ├── BookingPage.jsx
│   │   └── AdminDashboard.jsx
│   ├── hooks/                  # Custom hooks (useAuth, useFetch)
│   ├── utils/                  # Fonctions utilitaires
│   ├── App.jsx                 # Composant racine + React Router
│   └── main.jsx                # Point d'entrée Vite
├── vite.config.js
└── package.json
```

**Gestion de l'authentification JWT côté client :**

Le mécanisme d'authentification repose sur la **Context API** de React pour la gestion de l'état global, couplée à des **interceptors Axios** pour l'injection automatique des tokens :

```javascript
// api/axiosConfig.js — Configuration Axios avec interceptors JWT
import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api',
  headers: { 'Content-Type': 'application/json' },
});

// Interceptor de requête : injection automatique du token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Interceptor de réponse : refresh automatique si 401
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const { data } = await axios.post(
          `${api.defaults.baseURL}/auth/token/refresh/`,
          { refresh: refreshToken }
        );
        localStorage.setItem('access_token', data.access);
        originalRequest.headers.Authorization = `Bearer ${data.access}`;
        return api(originalRequest);
      } catch (refreshError) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }
    return Promise.reject(error);
  }
);

export default api;
```

**Valeur académique :** Ce pattern d'interceptors illustre le principe du **Proxy Pattern** (GoF) appliqué aux communications HTTP. L'injection transparente des tokens et le rafraîchissement automatique offrent une expérience utilisateur fluide tout en maintenant la sécurité des échanges.

---

## 3.3 Implémentation de la Sécurité (Groupe 1)

### 3.3.1 Modèle Utilisateur Personnalisé avec Gestion des Rôles par ENUM

Django offre la possibilité de substituer le modèle utilisateur par défaut via `AUTH_USER_MODEL`. Cette fonctionnalité est essentielle pour implémenter notre architecture de gestion des rôles. Nous avons adopté une approche **ENUM** (`TextChoices`) qui intègre le rôle directement dans le modèle utilisateur, éliminant la nécessité d'une table `Role` séparée :

```python
# accounts/models.py — Extrait du modèle utilisateur

class Utilisateur(AbstractBaseUser, PermissionsMixin):
    class RoleChoices(models.TextChoices):
        ADMIN = 'admin', 'Administrateur'
        CONTRACTOR = 'contractor', 'Prestataire'
        CUSTOMER = 'customer', 'Demandeur'

    id_utilisateur = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )
    email = models.EmailField(max_length=255, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    role = models.CharField(
        max_length=20,
        choices=RoleChoices.choices,
        default=RoleChoices.CUSTOMER,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom', 'prenom']
```

**Analyse académique :**

- `AbstractBaseUser` offre un contrôle total sur le modèle d'authentification, permettant l'utilisation de l'**email** comme identifiant de connexion.
- `PermissionsMixin` est conservé pour le support du panel d'administration Django, mais le contrôle d'accès principal repose sur le champ **`role` ENUM**.
- `set_password()` utilise le hachage **PBKDF2** avec un sel aléatoire, conforme aux recommandations du NIST SP 800-63B.

### 3.3.2 Permissions DRF Personnalisées

```python
# accounts/permissions.py — Permissions utilisées par les 3 groupes

class IsContractor(BasePermission):
    """Autorise uniquement les prestataires."""
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'contractor'
        )

class IsCustomer(BasePermission):
    """Autorise uniquement les demandeurs."""
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'customer'
        )

class IsAdminRole(BasePermission):
    """Autorise uniquement les administrateurs."""
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'admin'
        )
```

Ces classes de permissions sont utilisées dans les vues DRF via l'attribut `permission_classes`, offrant un contrôle déclaratif et composable de l'autorisation.

---

## 3.4 Implémentation du Module Prestataire (Groupe 2)

### 3.4.1 Modèle Prestataire avec ArrayField PostgreSQL

Le modèle `Prestataire` exploite les **types avancés de PostgreSQL** via l'ORM Django, notamment les `ArrayField` pour les champs multivalués :

```python
# prestataires/models.py — Modèle Prestataire (extrait)

from django.contrib.postgres.fields import ArrayField

class Prestataire(models.Model):
    id_prestataire = models.UUIDField(primary_key=True, default=uuid.uuid4)
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='prestataire_profil',
    )
    nom_entreprise = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    experience_annees = models.IntegerField(default=0)
    est_verifie = models.BooleanField(default=False)
    certifications = ArrayField(
        models.TextField(), default=list, blank=True
    )
    communes_couvertes = ArrayField(
        models.IntegerField(), default=list, blank=True
    )
```

**Points techniques notables :**

- **ArrayField** : type PostgreSQL natif (`TEXT[]`, `INTEGER[]`) exposé via l'ORM Django. Permet de stocker des listes sans table de jointure, réduisant la complexité relationnelle tout en offrant des opérations de filtrage spécialisées (`__contains`, `__overlap`).
- **OneToOneField** vers `Utilisateur` : un prestataire est un utilisateur avec un rôle `contractor`. Ce pattern d'**extension de profil** (*Profile Extension*) est recommandé par la documentation officielle de Django pour ajouter des données spécifiques à un sous-ensemble d'utilisateurs.

### 3.4.2 Sérialiseur avec Validation du Rôle

```python
# prestataires/serializers.py — Inscription prestataire

class PrestataireRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prestataire
        fields = ['nom_entreprise', 'description', 'experience_annees',
                  'certifications', 'communes_couvertes']

    def validate(self, attrs):
        user = self.context['request'].user
        if user.role != 'contractor':
            raise serializers.ValidationError(
                "Seuls les utilisateurs avec le rôle 'contractor' peuvent "
                "s'inscrire comme prestataire."
            )
        if Prestataire.objects.filter(utilisateur=user).exists():
            raise serializers.ValidationError(
                "Vous êtes déjà inscrit comme prestataire."
            )
        return attrs
```

**Analyse :** La validation au niveau du sérialiseur constitue une **double couche de sécurité** : la permission `IsContractor` vérifie le rôle au niveau de la vue, puis le sérialiseur re-vérifie et contrôle l'unicité. Cette approche défensive (*Defense in Depth*) est conforme aux bonnes pratiques de sécurité applicative.

### 3.4.3 Endpoints API Groupe 2

| Méthode | Endpoint | Permission | Description |
|---------|----------|------------|-------------|
| GET | `/api/prestataire/categories/` | Public | Lister les catégories actives |
| POST | `/api/prestataire/register/` | `contractor` | Créer profil prestataire |
| GET | `/api/prestataire/me/` | `contractor` | Obtenir son profil |
| PUT | `/api/prestataire/me/` | `contractor` | Modifier son profil |
| POST | `/api/prestataire/services/` | `contractor` | Ajouter un service |
| GET | `/api/prestataire/services/` | `contractor` | Lister ses services |
| PUT/DEL | `/api/prestataire/services/{id}/` | `contractor` | Modifier/supprimer |
| GET | `/api/prestataire/availability/` | `contractor` | Voir disponibilités |
| PUT | `/api/prestataire/availability/set/` | `contractor` | Définir disponibilités |
| GET | `/api/prestataire/verif-status/` | `contractor` | Statut vérification |
| GET | `/api/admin/prestataires/` | `admin` | Lister tous les prestataires |
| PUT | `/api/admin/prestataires/{id}/verify/` | `admin` | Vérifier un prestataire |

### 3.4.4 Workflow de Vérification Admin

Le processus de vérification d'un prestataire suit un flux à deux étapes :

1. **Soumission de documents** : le prestataire téléverse ses justificatifs (carte d'identité, diplômes, certificats) via `POST /api/prestataire/documents/`.
2. **Validation admin** : l'administrateur consulte les prestataires non vérifiés via `GET /api/admin/prestataires/` et modifie le statut via `PUT /api/admin/prestataires/{id}/verify/`.

```mermaid
graph LR
    P["Prestataire"] -->|"1. Upload documents"| API["API"]
    API -->|"2. Stockage"| DB["PostgreSQL"]
    A["Admin"] -->|"3. Consulte"| API
    API -->|"4. Liste"| A
    A -->|"5. Valide"| API
    API -->|"6. est_verifie=true"| DB
```

---

## 3.5 Implémentation du Module Commandes (Groupe 3)

### 3.5.1 Modèle Commande avec Machine à États

Le modèle `Commande` implémente un cycle de vie complet via un champ `statut` basé sur `TextChoices` :

```python
# commandes/models.py — Modèle Commande (extrait)

class Commande(models.Model):
    class StatutChoices(models.TextChoices):
        DEMANDEE = 'demandee', 'Demandée'
        ACCEPTEE = 'acceptee', 'Acceptée'
        EN_COURS = 'en_cours', 'En cours'
        TERMINEE = 'terminee', 'Terminée'
        ANNULEE = 'annulee', 'Annulée'
        REFUSEE = 'refusee', 'Refusée'

    id_commande = models.UUIDField(primary_key=True, default=uuid.uuid4)
    demandeur = models.ForeignKey(Demandeur, on_delete=models.CASCADE)
    prestataire = models.ForeignKey(
        Prestataire, on_delete=models.SET_NULL, null=True, blank=True  # Null until accepted
    )
    statut = models.CharField(
        max_length=50, choices=StatutChoices.choices,
        default=StatutChoices.DEMANDEE,
    )
    budget_dzd = models.IntegerField(blank=True, null=True)
    photos = ArrayField(models.TextField(), default=list, blank=True)
```

**Analyse :** Le champ `prestataire` est **nullable** (`null=True`) car il n'est assigné qu'après l'acceptation d'une proposition. Le `on_delete=SET_NULL` garantit que la suppression d'un prestataire ne cascade pas vers les commandes historiques, préservant l'intégrité des données d'audit.

### 3.5.2 Système de Propositions

Le système de propositions (*bidding*) permet à plusieurs prestataires de soumettre des offres sur une commande ouverte :

```python
# commandes/views.py — Acceptation d'une proposition (extrait)

class AcceptPropositionView(APIView):
    permission_classes = [IsAuthenticated, IsCustomer]

    def put(self, request, id_commande):
        commande = Commande.objects.get(
            id_commande=id_commande,
            demandeur__utilisateur=request.user,
        )

        proposition = Proposition.objects.get(
            id_proposition=request.data['id_proposition'],
            commande=commande,
        )

        # Accepter cette proposition
        proposition.statut = 'acceptee'
        proposition.save()

        # Refuser les autres propositions
        Proposition.objects.filter(commande=commande).exclude(
            id_proposition=proposition.id_proposition
        ).update(statut='refusee')

        # Mettre à jour la commande
        commande.prestataire = proposition.prestataire
        commande.statut = 'acceptee'
        commande.save()

        # Créer une entrée de suivi
        SuiviCommande.objects.create(
            commande=commande,
            statut='acceptee',
            commentaire=f"Proposition acceptée ({proposition.prix_propose_dzd} DZD).",
            par_utilisateur=request.user,
        )
```

**Pattern appliqué :** Ce code implémente le pattern **État** (*State Pattern*, GoF). L'acceptation d'une proposition déclenche une cascade atomique : mise à jour de la proposition, refus des concurrentes, affectation du prestataire, changement de statut et traçabilité. L'utilisation de `SuiviCommande` fournit un **journal d'audit** (*audit trail*) complet.

### 3.5.3 Traçabilité via SuiviCommande

Chaque changement de statut génère une entrée dans la table `suivi_commande`, créant un historique chronologique complet :

```python
# commandes/serializers.py — Création de commande avec suivi automatique

class CommandeCreateSerializer(serializers.ModelSerializer):
    def create(self, validated_data):
        user = self.context['request'].user
        demandeur = Demandeur.objects.get(utilisateur=user)
        validated_data['demandeur'] = demandeur
        commande = super().create(validated_data)

        # Entrée de suivi initiale
        SuiviCommande.objects.create(
            commande=commande,
            statut='demandee',
            commentaire='Commande créée par le demandeur.',
            par_utilisateur=user,
        )
        return commande
```

### 3.5.4 Recherche Multicritère

L'endpoint de recherche publique (`GET /api/search/`) offre un filtrage dynamique :

```python
# commandes/views.py — Recherche de services

class SearchServicesView(generics.ListAPIView):
    serializer_class = ServiceOffreSerializer
    permission_classes = [AllowAny]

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

**Points techniques :**
- **`__contains` sur ArrayField** : utilise l'opérateur PostgreSQL `@>` pour vérifier si l'array contient la valeur recherchée. Cela permet de filtrer les prestataires par commune couverte sans table de jointure.
- **Chaînage de filtres** : les `QuerySet` Django sont paresseux (*lazy*) — les filtres sont accumulés et compilés en une seule requête SQL optimisée.

### 3.5.5 Endpoints API Groupe 3

| Méthode | Endpoint | Permission | Description |
|---------|----------|------------|-------------|
| POST | `/api/demandeur/register/` | `customer` | Inscription demandeur |
| GET | `/api/demandeur/me/` | `customer` | Profil demandeur |
| POST | `/api/commandes/` | `customer` | Créer une commande |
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

## 3.6 Interfaces Utilisateur

### 3.6.1 Page d'Accueil

[Insérer Capture d'écran de l'accueil]

**Description :** La page d'accueil présente une **barre de recherche centrale** permettant de filtrer les prestataires par catégorie, localisation (wilaya/commune) et mots-clés. Les catégories de services (Plomberie, Électricité, Peinture, etc.) sont affichées sous forme de **cartes interactives** trilingues avec icônes.

### 3.6.2 Profil Prestataire

[Insérer Capture d'écran du profil prestataire]

**Description :** Le profil prestataire affiche les informations essentielles : photo, nom, entreprise, localisation, années d'expérience, statut de vérification (badge), et liste des services proposés avec prix en DZD. Les disponibilités hebdomadaires sont visualisées sous forme de calendrier.

### 3.6.3 Processus de Commande et Propositions

[Insérer Capture d'écran du formulaire de commande]

**Description :** Le flux de commande se déroule en étapes : (1) Création de la demande avec titre, description, catégorie, commune, budget et photos, (2) Réception des propositions de prestataires avec comparaison des prix, (3) Acceptation d'une proposition et suivi du statut en temps réel via la timeline.

### 3.6.4 Tableau de Bord Administrateur

[Insérer Capture d'écran du dashboard admin]

**Description :** Le dashboard présente les prestataires en attente de vérification, les statistiques de commandes par statut, et les actions de modération.

---

## 3.7 Défis Techniques et Solutions

### 3.7.1 Intégration Inter-Groupes

**Défi :** Les Groupes 2 et 3 dépendent fortement du Groupe 1 (Auth). Les modèles `Prestataire` et `Demandeur` utilisent `OneToOneField` vers `Utilisateur`, et les permissions DRF du Groupe 1 sécurisent tous les endpoints.

**Solution adoptée :**
- Définition d'un **contrat d'interface API** (Swagger/OpenAPI) partagé via `/api/docs/`.
- Utilisation systématique des **permissions du Groupe 1** (`IsContractor`, `IsCustomer`, `IsAdminRole`) dans les vues des Groupes 2 et 3.
- Convention de nommage stricte : `db_column` explicitement défini pour chaque FK, assurant la cohérence avec le `schema.sql`.

### 3.7.2 Gestion des Conflits Git

**Défi :** Avec 11 groupes travaillant simultanément, les conflits de merge sur les fichiers partagés (`settings.py`, `urls.py`, `requirements.txt`) étaient fréquents.

**Solution adoptée :**
- Workflow **Git Flow** : branche `main` stable, `develop` d'intégration, `feature/G{N}-nom` par groupe.
- Le `urls.py` principal utilise `include()` pour chaque app, minimisant les conflits.
- `settings.py` : les apps sont simplement ajoutées à `INSTALLED_APPS`.

```mermaid
gitgraph
    commit id: "Initial Setup"
    branch develop
    commit id: "Base Config"
    branch feature/G1-auth
    commit id: "User Model"
    commit id: "JWT Auth"
    checkout develop
    merge feature/G1-auth id: "Merge G1"
    branch feature/G2-prestataire
    commit id: "Prestataire Model"
    commit id: "Service CRUD"
    commit id: "Availability"
    branch feature/G3-commandes
    commit id: "Demandeur Model"
    commit id: "Commande Workflow"
    commit id: "Propositions"
    checkout develop
    merge feature/G2-prestataire id: "Merge G2"
    merge feature/G3-commandes id: "Merge G3"
    checkout main
    merge develop id: "Sprint Release"
```

### 3.7.3 Dépendances Circulaires entre Modules

**Défi :** Le module Commandes (G3) importe des modèles du module Prestataire (G2), créant une dépendance unidirectionnelle. Une dépendance circulaire aurait rendu les imports impossibles.

**Solution adoptée :**
- Architecture de dépendances **strictement acyclique** : G1 → G2 → G3 (jamais l'inverse).
- Utilisation de `settings.AUTH_USER_MODEL` (chaîne de caractères) au lieu d'imports directs pour le modèle utilisateur.
- Les imports entre G2 et G3 sont effectués au niveau du fichier (pas dans les fonctions), vérifiant l'absence de cycle à chaque `makemigrations`.

---

## 3.8 Conclusion Générale et Perspectives

### 3.8.1 Bilan du Projet

Le projet « Smart Local Platform for Service Providers » a permis de concevoir et de développer un **prototype fonctionnel** de marketplace de services locaux, adapté au contexte de la wilaya de Tiaret. Les principaux résultats pour les Groupes 1, 2 et 3 sont :

- **Module Authentification (G1)** : modèle utilisateur personnalisé avec rôles ENUM, JWT, réinitialisation de mot de passe, audit des connexions — **6 tables, 6 endpoints**.
- **Module Prestataire (G2)** : profil prestataire avec certifications et zones couvertes (ArrayField), catalogue de services, gestion de disponibilité, workflow de vérification admin — **5 tables, 12+ endpoints**.
- **Module Commandes (G3)** : cycle de vie complet des commandes (machine à états à 6 états), système de propositions avec acceptation/refus automatisé, traçabilité chronologique, recherche multicritère, favoris — **5 tables, 13+ endpoints**.
- **Total : 16 tables, 31+ endpoints API** documentés via Swagger.

D'un point de vue académique, ces trois modules démontrent la maîtrise de concepts fondamentaux : **modèle utilisateur personnalisé** (AbstractBaseUser), **contrôle d'accès par rôle** (RBAC logique), **design patterns** (State, Proxy, Profile Extension), **types PostgreSQL avancés** (ArrayField), et **architecture modulaire Django**.

### 3.8.2 Perspectives et Évolutions Futures

| Axe | Description | Impact attendu |
|-----|-------------|----------------|
| **IA avancée** | Moteur de recommandation (filtrage collaboratif + NLP) | Personnalisation |
| **Paiement en ligne** | Passerelles CIB, EDAHABIA, Stripe | Monétisation |
| **Déploiement Cloud** | Docker + Kubernetes (AWS/GCP) | Scalabilité |
| **PWA** | Progressive Web App | Hors-ligne |
| **KYC** | Vérification d'identité automatisée | Confiance |
| **Multilinguisme** | Support arabe (RTL) + français | Accessibilité |
| **Analytics BI** | Dashboards prestataires (tendances, revenus) | Aide à la décision |

```mermaid
graph LR
    subgraph "V1 - Sprint Actuel"
        A["Auth + JWT"]
        B["CRUD Prestataires"]
        C["Commandes + Propositions"]
    end

    subgraph "V2 - Evolutions"
        D["Avis et Notations"]
        E["Chat Temps Reel"]
        F["IA Recommandation"]
        G["Paiement en ligne"]
    end

    subgraph "V3 - Vision"
        H["Cloud K8s"]
        I["Multi-langue"]
        J["KYC Automatise"]
    end

    A --> D
    B --> F
    C --> G
    C --> D
    D --> F
    E --> H
    F --> H
    G --> H
    H --> I
    H --> J
```

### 3.8.3 Mot de Fin

La plateforme « Smart Local Platform » répond à un besoin réel et documenté dans l'économie locale algérienne. En combinant les meilleures pratiques de l'ingénierie logicielle — architecture modulaire, sécurité par conception, approche API-First — avec des technologies modernes et éprouvées, ce projet pose les bases d'un outil capable de **professionnaliser le marché des services locaux**, de **restaurer la confiance** entre prestataires et demandeurs, et de contribuer à la **digitalisation** de l'économie de la wilaya de Tiaret.

---

> **Références du chapitre :**
> - Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley.
> - NIST. (2017). *SP 800-63B: Digital Identity Guidelines — Authentication and Lifecycle Management*.
> - Django Software Foundation. (2024). *Django Documentation — Custom User Model*. https://docs.djangoproject.com/
> - Chacon, S., & Straub, B. (2014). *Pro Git* (2nd ed.). Apress.
> - Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley.
