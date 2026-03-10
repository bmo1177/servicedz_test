# Chapitre II : Analyse et Conception du Module Tableau de Bord

## Groupe 9 — Module Tableau de Bord (Dashboard & Statistics)

---

## 2.1 Introduction

Ce chapitre présente la phase d'analyse et de conception du module Tableau de Bord (Dashboard). Contrairement aux autres groupes (G1-G4), notre module **ne gère pas la création ou la persistance de nouveaux objets**. Il s'agit d'un module d'**agrégation et d'analyse de données (Data Warehouse conceptuel)**. 
Nous y formalisons les besoins fonctionnels via des diagrammes UML (cas d'utilisation), puis nous définissons la stratégie d'extraction et de calcul des données à partir des tables existantes (sans nouvelles tables MERISE). L'objectif est de produire des modèles abstraits servant de **contrat de développement** pour l'implémentation technique.

---

## 2.2 Analyse des Besoins Fonctionnels

### 2.2.1 Acteurs du Module

| Acteur | Description | Besoins analytiques principaux |
|--------|-------------|--------------------------------|
| **Administrateur** | Utilisateur avec rôle `admin` | Vue macroscopique, croissance, santé financière (revenus globaux), modération. |
| **Prestataire** | Utilisateur avec rôle `contractor` | Suivi des revenus individuels, historique financier, réputation (distribution des avis). |
| **Demandeur** | Utilisateur avec rôle `customer` | Historique de dépenses, volume d'activité sur la plateforme. |

### 2.2.2 Diagramme de Cas d'Utilisation

L'architecture métier de ce module peut être représentée par le diagramme de cas d'utilisation suivant :

```mermaid
graph LR
    subgraph Acteurs
        A["Administrateur"]
        P["Prestataire"]
        D["Demandeur"]
    end

    subgraph "Module Dashboard G9"
        UC1["Visualiser les statistiques globales (Overview)"]
        UC2["Analyser la croissance utilisateurs"]
        UC3["Superviser la répartition des statuts de jobs"]
        UC4["Suivre les revenus generes (Plateforme)"]
        UC5["Consulter les verifications en attente"]
        UC6["Telecharger/Exporter les rapports"]

        UC7["Visualiser ses performances (Overview)"]
        UC8["Suivre ses revenus individuels"]
        UC9["Analyser la distribution de ses avis (1-5 etoiles)"]

        UC10["Visualiser son activite globale (Overview)"]
        UC11["Suivre ses depenses (Budget moyen)"]
    end

    A --> UC1
    A --> UC2
    A --> UC3
    A --> UC4
    A --> UC5
    A --> UC6

    P --> UC7
    P --> UC8
    P --> UC9

    D --> UC10
    D --> UC11
```

### 2.2.3 Besoins Fonctionnels Détaillés

| ID | Besoin | Priorité | Description |
|----|--------|----------|-------------|
| BF-01 | Vue globale Admin | Haute | Dashboard affichant compteurs (utilisateurs, sessions actives 24h, commandes totales). |
| BF-02 | Historique de revenus Admin | Haute | Répartition mensuelle CA (12 derniers mois). |
| BF-03 | Modération Prestataires | Haute | Interface pour visualiser rapidement les prestataires `est_verifie=false`. |
| BF-04 | Vue Prestataire (Revenus) | Moyenne | Mêmes graphiques que l'admin, mais filtrés `request.user`. |
| BF-05 | Vue Prestataire (Avis) | Moyenne | % des notes (ex: 80% 5 étoiles, 10% 4 étoiles, etc). |
| BF-06 | Export CSV/PDF | Basse | Possibilité d'exporter les statistiques brutes (mocké). |
| BF-07 | Sécurité | Critique | Isolation des données par utilisateur. |

---

## 2.3 Approche d'Agrégation (Data Engineering)

### 2.3.1 Le Choix Zéro Nouvelle Table

**Choix de conception :**
Nous aurions pu créer des tables supplémentaires (ex: `StatistiquesJournalieres`) mises à jour via des tâches CRON (Celery). 
Néanmoins, nous avons décidé de **calculer toutes les statistiques à la volée** (on-the-fly) en utilisant l'ORM Django.

**Justification :**
1. **Zéro Redondance** : Les données existent déjà dans `Commande`, `Utilisateur`, etc. Les dupliquer engendrerait des risques de désynchronisation.
2. **Temps Réel** : Les statistiques (notamment les revenus ou sessions actives 24h) sont toujours précises à la milliseconde de la requête client.
3. **Simplicité** : Réduit la dette technique. La base de données PostgreSQL est suffisamment optimisée pour répondre à ces requêtes agrégées en moins de 10-20ms.

### 2.3.2 Cartographie des Sources de Données

Le module *Dashboard* extrait ses métriques des collections construites par d'autres groupes :

| Métrique Ciblée | Source de Données (Entité) | Filtrage / Jointure | Outil d'Agrégation SQL |
|-----------------|----------------------------|---------------------|------------------------|
| **Total Utilisateurs Actifs** | `Utilisateur` (G1) | `est_actif=True` | `Count()` |
| **Démographie Rôle** | `Utilisateur` (G1) | par `role` | `Count()` + `Group By` |
| **Sessions Récents (24h)** | `HistoriqueConnexion` (G1) | `timestamp >= NOW() - 24h` et `succes=True` | `Count()` |
| **Volume de Commandes** | `Commande` (G3) | aucun / par statut | `Count()` |
| **Chiffre d'Affaires CA** | `Commande` (G3) | `statut='terminee'` | `Sum('budget_dzd')` |
| **Évaluations (Réputation)** | `Avis` (G4) | liées à `id_cible` de l'utilisateur concerné | `Avg('note')` + Distribution |
| **Tâches Admin** | `Prestataire` (G2) | `est_verifie=False` | `Count()` + Projection de la liste |

---

## 2.4 Diagrammes de Séquence

### 2.4.1 Récupération des Données du Tableau de Bord par un Administrateur

```mermaid
sequenceDiagram
    actor A as Admin
    participant WEB as Interface Web
    participant API as API DRF (G9)
    participant DB as PostgreSQL (G1,G3)

    A->>WEB: Ouvre la page Dashboard Overview
    WEB->>API: GET /api/dashboard/admin/overview/
    Note over API: Verifie IsAdminRole
    API->>DB: COUNT sur table utilisateur
    API->>DB: SUM(budget_dzd) WHERE statut='terminee' sur table commande
    API->>DB: COUNT sur historique_connexion (24h)
    DB-->>API: Resultats aggreges
    API-->>WEB: JSON 200 OK (Data unifiée)
    WEB-->>A: Affichage des widgets (KPIs)
```

### 2.4.2 Récupération des Statistiques d'un Prestataire

```mermaid
sequenceDiagram
    actor P as Prestataire
    participant WEB as Interface Web
    participant API as API DRF (G9)
    participant DB as PostgreSQL (G3,G4)

    P->>WEB: Ouvre la page "Mes Statistiques"
    WEB->>API: GET /api/dashboard/prestataire/earnings/
    Note over API: Verifie IsContractor + request.user
    API->>DB: TRUNC_MONTH sur commande.created_at + SUM(budget_dzd)
    Note over DB: WHERE id_prestataire = request.user.prestataire
    DB-->>API: Series temporelles aggregées
    API-->>WEB: JSON 200 OK (Time-series)
    WEB-->>P: Rendu du graphique (Courbe des revenus)
```

---

## 2.5 Modélisation Logique des Projections (DTOs SQL)

Le MLD (Modèle Logique de Données) de ce module s'apparente plus à un dictionnaire de résultat JSON (Data Transfer Objects) qu'à des tables relationnelles.

### 2.5.1 Répartition Mensuelle (Revenu / Dépenses)

*Structure générée dynamiquement par `TruncMonth` :*
```
REVENUE_BY_MONTH_PROJECTION (month, total_revenue, total_jobs)
    - month : DATE (Tronqué au 1er jour du mois)
    - total_revenue : DECIMAL (Somme des budgets en DZD)
    - total_jobs : INTEGER (Comptage des ID Commandes)
```

### 2.5.2 Distribution des Notes (Prestataire)

*Structure générée dynamiquement par un regroupement SQL :*
```
REVIEW_DISTRIBUTION_PROJECTION (note, count, percentage)
    - note : INTEGER (1, 2, 3, 4, 5)
    - count : INTEGER (Nombre d'avis ayant cette note)
    - percentage : DECIMAL (Ratio sur l'ensemble des notes du prestataire)
```

---

## 2.6 Conclusion du Chapitre

Ce chapitre a mis en lumière la position analytique du module Tableau de Bord (G9). En concevant une architecture basée **exclusivement sur des requêtes SQL d'agrégation performantes**, sans dupliquer de données (pas de nouveau MCD/MLD à provisionner), il garantit le principe de "**Single Source of Truth**" (Source Unique de Vérité) pour l'application. 

L'analyse des cas d'utilisation par profil (Admin, Prestataire, Demandeur) définit un contrat d'interface (Endpoints REST) clair via 10 requêtes analytiques ciblées.

Le chapitre suivant présentera la **réalisation technique** : implémentation en Django des requêtes spéciales (`TruncMonth`, `Sum`), la structuration des sérialiseurs et des vues de l'API REST.

---

> **Références :**
> - Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide*. Addison-Wesley.
> - PostgreSQL Documentation. (2024). *Aggregate Functions*.
