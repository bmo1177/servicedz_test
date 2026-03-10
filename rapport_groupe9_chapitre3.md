# Chapitre III : Réalisation et Tests du Module Tableau de Bord

## Groupe 9 — Module Tableau de Bord (Dashboard & Statistics)

---

## 3.1 Introduction

Ce chapitre présente la réalisation technique du module Tableau de Bord (Dashboard & Statistics). L'objectif est de démontrer comment notre équipe (Groupe 9) s'est servie de l'ORM de Django (Fonctions Database-Level) pour développer l'ensemble des cas d'utilisation (KPIs) identifiés au Chapitre II, pour les trois rôles : **Admin**, **Prestataire**, et **Demandeur**.
Nous détaillerons l'architecture Django, le code SQL d'agrégation transformé en Python ORM, les serializers de configuration de réponse JSON et la structure de notre sécurité.

---

## 3.2 Architecture Applicative

### 3.2.1 Structure de l'Application Django

L'application `dashboard` respecte le modèle MVC natif de Django (Modèle, Vue, Template) avec l'intégration de Rest Framework :

```text
A6/
├── dashboard/
│   ├── __init__.py
│   ├── apps.py               # Enregistrement du module
│   ├── serializers.py        # 6 Serilisers DTO pour formater JSON (Admin/Utilisateurs)
│   ├── views.py              # 11 Vues API effectuant le requêtage de stats
│   └── urls.py               # Routes /api/dashboard/* avec namespaces
```

### 3.2.2 Intégration dans le Projet Global

Les configurations d'activation du système ont été rajoutées aux fichiers principaux du serveur :

**`config/settings.py`** :
```python
INSTALLED_APPS = [
    # ...
    'dashboard',
]
```

**`config/urls.py`** :
```python
urlpatterns = [
    # ...
    # Groupe 9 — Dashboard
    path('api/dashboard/', include('dashboard.urls')),
]
```

---

## 3.3 Implémentation de L'Extract-Transform (Couche API)

La spécificité de notre groupe repose sur l'exploitation des calculs via base de données (PostgreSQL 17). 

### 3.3.1 Agrégation Scalaire Initiale (`AdminOverviewView`)

Le retour de variables globales pour le **Admin Dashboard** est traité par des fonctions `Count()` simples :

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.models import Utilisateur, HistoriqueConnexion
from commandes.models import Commande
from prestataires.models import Prestataire

class AdminOverviewView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        total_users = Utilisateur.objects.filter(est_actif=True).count()
        total_commandes = Commande.objects.count()
        
        # Somme directe avec validation des valeurs nuls
        rev_result = Commande.objects.filter(statut='terminee').aggregate(total=Sum('budget_dzd'))
        total_revenue = rev_result['total'] or 0.0

        pending_verifications = Prestataire.objects.filter(est_verifie=False).count()
        
        # ... Reste du code ...
```

### 3.3.2 Séries Temporelles Évoluées (`AdminRevenueByMonthView`)

Générer des diagrammes en barres ou des courbes nécessite une chronologie groupée (Timestamp). Nous avons implémenté la fonction de l'ORM `TruncMonth`.

```python
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth

class AdminRevenueByMonthView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        time_12_months_ago = timezone.now() - timezone.timedelta(days=365)
        
        # L'équivalent de GROUP BY en SQL
        revenue_data = Commande.objects.filter(
            statut='terminee',
            created_at__gte=time_12_months_ago
        ).annotate(
            month=TruncMonth('created_at')
        ).values('month').annotate(
            total_revenue=Sum('budget_dzd'),
            total_jobs=Count('id_commande')
        ).order_by('month')

        # DTO Format
        serializer = RevenueByMonthSerializer(revenue_data, many=True)
        return Response(serializer.data)
```
**Analyse** : Au lieu d'importer toute la table (`O(n)` en récupération mémoire), PostgreSQL réalise un `DATE_TRUNC()` combiné avec des fonctions de groupe (`O(1)` pour l'API REST).

### 3.3.3 Logique des Pourcentages Complexes (`PrestataireReviewDistributionView`)

Nous avons géré l'analyse proportionnelle d'avis 1-5 étoiles grâce à des filtres post-agrégation avant le binding HTTP :

```python
class PrestataireReviewDistributionView(APIView):
    permission_classes = [IsContractor]

    def get(self, request):
        total_reviews = Avis.objects.filter(id_cible=request.user).count()
        
        # GROUP BY Note
        dist = Avis.objects.filter(id_cible=request.user).values('note').annotate(
            count=Count('id_avis')
        ).order_by('-note')
        
        # Injection du pourcentage post Requêtage pour la vue Frontend (React Recharts)
        results = []
        for item in dist:
            item['percentage'] = round((item['count'] / total_reviews) * 100, 2)
            results.append(item)
            
        serializer = ReviewDistributionSerializer(results, many=True)
        return Response(serializer.data)
```

---

## 3.4 Sérialiseurs DRF (Data Transfer Objects)

Les sérialiseurs du G9 visent à unifier le typage des réponses pour que le **Groupe 6 (Frontend)** puisse consommer directement de la donnée formattée.

```python
from rest_framework import serializers

class RevenueByMonthSerializer(serializers.Serializer):
    month = serializers.DateField()
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_jobs = serializers.IntegerField()

class PrestataireOverviewSerializer(serializers.Serializer):
    total_jobs = serializers.IntegerField()
    completed_jobs = serializers.IntegerField()
    total_earnings = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_rating = serializers.DecimalField(max_digits=3, decimal_places=2)
    total_reviews = serializers.IntegerField()
```

*(Nous utilisons Systematically `serializers.Serializer` au lieu de `serializers.ModelSerializer` car les données retournées sont des statistiques agrégées (dictionnaires Python) et non des instances de base de données brutes).*

---

## 3.5 Permissions et Sécurité d'Extraction

### 3.5.1 Accès Contrôlés (Isolation de Lignes Multi-Ténants)

L'importation du code de sécurité RBAC (Groupe 1 : Auth) nous a permis d'assigner rigoureusement qui observe qui.

```python
from accounts.permissions import IsAdminRole, IsContractor, IsCustomer
```

1. **`IsAdminRole`** : Limite la vue globale sur les métriques mondiales du système (12 mois CA, Utilisateurs).
2. **`IsContractor`** / **`IsCustomer`** : Ne donnent pas le droit d'observer d'autres individus. Le Dashboard limite automatiquement ses recherches à un espace individuel :
```python
# Force la récupération des statistiques uniquement liées à request.user
total_jobs = Commande.objects.filter(prestataire__utilisateur=request.user).count()
```

---

## 3.6 Endpoints Déployés (10 Services API REST)

Nous avons validé les endpoints et tests suivants dans **Swagger** (`GET /api/docs/`) :

| Méthode | Endpoint | Permission | Fonction (Statistique REST) |
|---------|----------|------------|-----------------------------|
| GET | `/api/dashboard/admin/overview/` | `admin` | Compteurs Card & Trafic Plateforme |
| GET | `/api/dashboard/admin/users/` | `admin` | Courbe de Croissance Utilisateur |
| GET | `/api/dashboard/admin/jobs/` | `admin` | Distribution des travaux (Pie chart) |
| GET | `/api/dashboard/admin/revenue/` | `admin` | Histogramme financier mensuel global |
| GET | `/api/dashboard/admin/verifications/` | `admin` | Pile de ModérationPrestataires en attente |
| GET | `/api/dashboard/prestataire/overview/` | `contractor`| KPIs perso (Argent total, % Complétion) |
| GET | `/api/dashboard/prestataire/earnings/`| `contractor`| Histogramme Revenu mensuel Perso |
| GET | `/api/dashboard/prestataire/reviews/` | `contractor`| Réputation, diagramme radar des notes |
| GET | `/api/dashboard/demandeur/overview/`  | `customer`  | Total Actions et Evaluation moyenne|
| GET | `/api/dashboard/demandeur/spending/`  | `customer`  | Suivi du Budget personnel (Courbe) |

---

## 3.7 Validation et Tests

Les opérations complètes de validation d'absence d'erreurs d'intégration dans `Manage.py` renvoient un code succès complet :

| Vérification | Commande | Résultat |
|-------------|----------|----------|
| Vérification structure web | `python manage.py check` | ✅ `System check identified no issues (0 silenced)` |
| Vérification du typage Views| Accès `localhost/api/docs` | ✅ Les 10 Endpoints Dashboard s'affichent correctement |

---

## 3.8 Conclusion du Chapitre

Le module Tableau de Bord (G9) est aujourd'hui 100% opérationnel ! Par le biais de `django.db.models`, il garantit que les calculs de plateforme complexes ne ralentissent ni le service Backend ni le service Frontend. Les sérialiseurs de structures agnostiques que nous avons implémentés (`ReviewDistributionSerializer`, `RevenueByMonthSerializer`) permettent aux architectes Frontend du **Groupe 6** d'incorporer directement notre JSON sortant en entrée des packages comme Recharts (React.js) ou Chart.js ! 

Cette finalisation confère à notre Solution Smart Local la visibilité analytique promise pour chaque utilisateur, et marque la clôture des dépendances métiers du Back-Office !

---

> **Références :**
> - Django Software Foundation. (2024). *Django QuerySet API Reference*.
> - Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns*. Addison-Wesley.
