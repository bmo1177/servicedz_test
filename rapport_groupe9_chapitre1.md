# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 9 — Module Tableau de Bord (Dashboard & Statistics)

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 9** dans le cadre du projet de fin d'études « Smart Local Platform for Service Providers ». Notre module est responsable de la **centralisation et de l'analyse des données** de la plateforme, offrant des visualisations synthétiques essentielles pour l'administration et le suivi des performances des utilisateurs (prestataires et demandeurs).

Ce premier chapitre situe le projet dans son contexte général, identifie la problématique à laquelle il répond, et présente les outils technologiques utilisés pour l'agrégation et l'exposition des indicateurs clés de performance (KPIs).

---

## 1.2 Contexte et Problématique

### 1.2.1 Le Besoin de Pilotage et d'Analyse

Dans le cadre d'une plateforme de mise en relation comme la nôtre, déployée dans la wilaya de Tiaret, la collecte de données (inscriptions, commandes, avis) est massive. Cependant, sans un outil de synthèse adéquat, **la donnée brute est inexploitable**. 

### 1.2.2 Problématique Identifiée

La problématique principale réside dans la restitution intelligente de l'information :
1. **Pilotage Administratif** : Comment l'administrateur peut-il évaluer la santé financière et la croissance de la plateforme rapidement ?
2. **Suivi Prestataire** : Comment un prestataire peut-il visualiser l'évolution de ses revenus et analyser sa réputation sans avoir à calculer manuellement ses statistiques ?
3. **Historique Client** : Comment un demandeur peut-il suivre son budget dépensé sur la plateforme ?

### 1.2.3 Objectifs du Module Tableau de Bord (G9)

Notre module répond à ces problématiques en fournissant un système d'analyse de données axé sur trois profils distincts :

| Audience | Fonctionnalités Clés |
|----------|----------------------|
| **Administrateur** | Indicateurs globaux (CA, utilisateurs, commandes), flux d'inscriptions (30j), revenus (12m), alertes (vérifications en attente). |
| **Prestataire** | Revenus cumulés, historique des gains mensuels, analyse de la distribution des avis (1-5 étoiles), taux de complétion. |
| **Demandeur** | Volume de commandes passées, budget total dépensé, répartition temporelle des dépenses. |

---

## 1.3 Présentation Globale du Projet

### 1.3.1 Architecture Modulaire

Le projet « Smart Local Platform » est divisé en plusieurs modules pris en charge par différents groupes. Le module Dashboard (G9) possède une particularité unique : c'est un module hautement **transverse**. Il observe et agrège les données générées par presque tous les autres groupes, sans pour autant altérer leur fonctionnement métier.

```mermaid
graph TD
    G1["G1 : Auth & Utilisateurs"]
    G2["G2 : Prestataires & Services"]
    G3["G3 : Commandes & Flux"]
    G4["G4 : Avis & Réputation"]
    G9["G9 : Dashboard & Statistiques ★"]

    G1 -.->|"Sessions, Rôles"| G9
    G2 -.->|"Vérifications"| G9
    G3 -.->|"Budgets, Statuts"| G9
    G4 -.->|"Notes, Évaluations"| G9

    style G9 fill:#3F51B5,stroke:#333,stroke-width:3px,color:#fff
```

### 1.3.2 Dépendances

Notre module dépend intrinsèquement du travail des groupes précédents en termes de **modèles de données** :
- **Groupe 1** : Comptes utilisateurs (`Utilisateur`) et historiques de connexion.
- **Groupe 2** : Profils prestataires (`Prestataire`).
- **Groupe 3** : Transactions et activités (`Commande`).
- **Groupe 4** : Retours qualité (`Avis`).

Il dépend également du **Groupe 6 (Frontend)** pour le rendu visuel (graphiques) des données JSON que nous exposons via notre API REST.

---

## 1.4 Outils et Technologies Utilisés

### 1.4.1 Stack Technique Backend

| Technologie | Version | Rôle dans le module G9 |
|-------------|---------|------------------------|
| **Python** | 3.12 | Langage de programmation backend |
| **Django** | 6.0.3 | Framework web MVC (utilisation avancée de l'ORM) |
| **Django REST Framework** | 3.15 | Construction de l'API de données |
| **PostgreSQL** | 17 | Moteur de base de données relationnelle |

### 1.4.2 Optimisation Base de Données (Agrégation SQL)

L'une des contraintes majeures de ce module est la performance. Au lieu de ramener des milliers d'objets Python en mémoire pour les additionner (générant des goulots d'étranglement), nous exploitons la puissance du moteur de base de données PostgreSQL via l'ORM Django :
- Utilisation intensive de `Sum`, `Count`, `Avg`.
- Agrégations temporelles via `TruncMonth` et `TruncDate`.
- Traitement côté serveur de base de données (Database-side computation).

### 1.4.3 Méthodologie de Travail

Le développement a suivi un processus analytique en plusieurs étapes :

| Phase | Activités |
|-------|-----------|
| **Phase 1** | Étude des modèles de données des G1, G2, G3 et G4. |
| **Phase 2** | Définition des indicateurs clés (KPIs) pour chaque rôle (Admin, Prestataire, Demandeur). |
| **Phase 3** | Développement des requêtes d'agrégation optimisées via l'ORM Django. |
| **Phase 4** | Construction des vues API (DRF) et sécurisation des accès. |

---

## 1.5 Conclusion du Chapitre

Ce chapitre d'introduction a défini le rôle crucial du module Tableau de Bord (G9) au sein de la plateforme. En se basant sur une approche Data Warehouse conceptuelle (sans création de nouvelles tables), ce module utilise la robustesse de PostgreSQL et de Django pour exposer des indicateurs de santé et de performance vitaux pour tous les utilisateurs.

Le chapitre suivant détaillera la méthodologie d'extraction, la modélisation à travers les diagrammes UML (cas d'utilisation), ainsi que notre approche technique concernant l'agrégation de données.

---

> **Références :**
> - Django Software Foundation. (2024). *Django Documentation - Aggregation*. https://docs.djangoproject.com/
> - Tom Christie et al. (2024). *Django REST Framework Documentation*. https://www.django-rest-framework.org/
