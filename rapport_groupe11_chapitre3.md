# Chapitre III : Réalisation et Tests

## Groupe 11 — Module IA & Recommandations

---

## 3.1 Introduction

Ce dernier chapitre dévoile la concrétisation technique du Module d'Intelligence Artificielle. Nous y abordons l'architecture du code source Django, l'implémentation des algorithmes de recommandation mis en lumière au Chapitre II, ainsi que l'exposition des API REST avec `Django REST Framework`. Enfin, un bilan des tests effectués viendra prouver l'efficacité empirique des Endpoints bâtis.

---

## 3.2 Structure de l'Application

Le module IA (app nommée `ai`) a été intégré au dossier racine Django après exécution de `startapp ai`.

```text
ai/
├── algorithms.py          # Le coeur du module (Filtrages)
├── ml_models.py           # Inférence, entraînement, et gestion du Random Forest
├── models.py              # Tables mineures de cache (Feedback & Predict)
├── permissions.py         # Extensions IAM (IsAuthenticated & Admin restreint)
├── serializers.py         # Classes de formatage des dict() en JSON
├── urls.py                # Routage des 11 API Endpoints
└── views.py               # Contrôleurs CRUD DRF
```

Le module injecte également en racine le répertoire `/models/` contenant `price_prediction.pkl`, le modèle gelé, prêt à l'emploi.

---

## 3.3 Implémentation du Cœur Algorithmique

### 3.3.1 Algorithmes sous `algorithms.py`

Nous avons transformé des théories de Matching en requêtes de Base de Données optimisées par le compilateur Django.

*Exemple du code pour la gestion du Top Rated + Trending Combiné :*
```python
def popularity_based(limit=10):
    one_week_ago = timezone.now() - timedelta(days=7)
    
    trending = Prestataire.objects.filter(
        commandes_recues__created_at__gte=one_week_ago,
        est_verifie=True
    ).annotate(
        total_jobs_=Count('commandes_recues'),
        note_moyenne_=Avg('avis_recus__note')
    ).order_by('-total_jobs_')[:limit]
    
    # ... Formatage JSON
```

### 3.3.2 Machine Learning via `ml_models.py`

Le script gère à la fois de multiples cycles d'apprentissage virtuels si le dataset est vide (Mock-up Dataset Safety Mode) et le rafraîchissement des prédictions basé sur de réels "budget" approuvés par les Demandeurs récents (Commandes de G3).

---

## 3.4 Exposition de l'Interface API REST

Tous les algorithmes ont été isolés derrière des **EndPoints d'API Asynchrones**.
Ces points de terminaisons se répartissent sous le parapluie URI : `/api/ai/*` via `ViewSet`.

| Méthode | Route | Permission requise | Description |
|---|---|---|---|
| `GET` | `/api/ai/recommendations/for-you/` | Authentifié (*) | Retourne un feed croisé complet adaptatif (Cold start) |
| `GET` | `/api/ai/recommendations/similar/{uuid}/` | Publique | Filtre orienté contexte strict NLP |
| `POST` | `/api/ai/predict/price/` | Publique | Invoque Scikit-Learn avec Cat/Commune ID |
| `POST` | `/api/ai/recommendations/feedback/`| Authentifié | Tracke l'enregistrement analytique post-interaction |
| `GET` | `/api/ai/trending/` | Publique | Tendances pures à vocation Vitrine Accueil |

*(*) Si l'Endpoint `for-you/` est appelé sans token, il se mute dynamiquement en `/api/ai/trending/` sans lever d'erreur bloquante (Fail-Safe Frontend).*

---

## 3.5 Tests et Validations

Différents niveaux de contrôle qualité ont certifié la résilience du module 11 :

### 3.5.1 Résolution de Dépendances
Nous avons documenté et figé les sous-dépendances (`scikit-learn`, `joblib`, `requests`, `numpy`) tout en résorbant l'erreur `Avis ModuleNotFound` initiale due à un remaniement structurel des apps distantes (Groupe 3/4). Le logiciel compile le `manage.py check` avec mention vierge.

### 3.5.2 Exécution Postman / Swagger UI

A travers `http://localhost:8000/api/docs/` (Module DRF Spectacular), le module s'est vu certifié "Prêt à être intégré par les Front-Ends (G6/G7)". 
- La requête **Predict Price** délivre un JSON contenant : `predicted_price_min`, `predicted_price_max` et un indice `confidence`.
- Le **Provider Score** gère gracieusement les valeurs nulles (Prestataires sans avis n'imposent aucune exception dans la boucle matricielle).

---

## 3.6 Conclusion Générale

L'ambition première du Groupe 11 consistait à greffer une interface hautement interactive aux tables complexes créées par l'ensemble de la promotion (Commandes, Profils, Localisation).

En moins de temps que prévu, l'implémentation des filtres spatiaux et collaboratifs offre **une expérience "App Store" attrayante**. L'introduction expérimentale d'un arbre décisionnel Scikit-Learn en Python natif prouve par ailleurs que des calculs avancés peuvent parfaitement coéxister dans une interface REST standard Django, sans complexifier l'infrastructure AWS/GCP en déploiement de production.
