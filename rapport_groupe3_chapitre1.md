# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 3 — Module Demandeur & Commandes

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 3** dans le cadre du projet de fin d'études « Smart Local Platform for Service Providers ». Notre module est responsable de la **gestion des demandeurs (clients)** et du **cycle de vie complet des commandes**, incluant le système de propositions/enchères, la traçabilité des statuts, la recherche multicritère de services et la gestion des favoris.

Ce premier chapitre situe le projet dans son contexte, identifie la problématique spécifique que notre module adresse, et présente les outils technologiques utilisés.

---

## 1.2 Contexte et Problématique

### 1.2.1 Contexte Local

Dans la wilaya de Tiaret, trouver un prestataire de services fiable à un prix raisonnable reste un défi quotidien pour les citoyens. Le processus actuel — bouche-à-oreille, groupes Facebook, panneaux d'affichage — ne permet **ni la comparaison** des offres, **ni le suivi** des prestations, **ni la traçabilité** des échanges.

### 1.2.2 Problématique Spécifique du Module Commandes

Du point de vue du **demandeur**, les problèmes identifiés sont :

1. **Impossibilité de comparer les offres** : le demandeur contacte les prestataires un par un, sans vision globale des prix et disponibilités.
2. **Absence de suivi** : aucun mécanisme ne permet de suivre l'avancement d'une prestation une fois engagée.
3. **Pas de traçabilité** : en cas de litige, aucun historique formalisé n'existe.
4. **Difficulté de réservation** : pas de système de commande structuré avec confirmation et planification.

### 1.2.3 Objectif du Module Commandes (G3)

Notre module vise à créer un **workflow complet de commande** répondant à ces problèmes :

| Fonction | Problème adressé |
|----------|-----------------|
| Profil demandeur | Identification structurée du client |
| Création de commandes | Réservation formalisée |
| Système de propositions | Comparaison des offres |
| Machine à états (6 statuts) | Suivi en temps réel |
| Historique de suivi | Traçabilité complète |
| Recherche multicritère | Découverte de services |
| Favoris | Fidélisation prestataire-client |

---

## 1.3 Présentation Globale du Projet

### 1.3.1 Architecture Modulaire

Le projet est développé par **11 groupes** travaillant en parallèle. Le module Commandes (G3) occupe une position **centrale** dans l'architecture, car il relie les demandeurs (clients) aux prestataires via le processus transactionnel :

```mermaid
graph TD
    G1["G1 : Core / Auth"]
    G2["G2 : Prestataire"]
    G3["G3 : Commandes ★"]
    G4["G4 : Avis"]
    G5["G5 : Messagerie"]
    G9["G9 : Notifications"]

    G1 -->|"Utilisateur + Permissions"| G3
    G2 -->|"Prestataire + Services + Catégories"| G3
    G3 -->|"Commandes terminées"| G4
    G3 -->|"Contexte commande"| G5
    G3 -->|"Événements statut"| G9

    style G3 fill:#2196F3,stroke:#333,stroke-width:3px,color:#fff
```

### 1.3.2 Dépendances avec les Groupes 1 et 2

Notre module dépend de **deux modules en amont** :

| Groupe | Dépendance | Éléments utilisés |
|--------|-----------|-------------------|
| **G1 — Auth** | Authentification + Rôles | `Utilisateur`, `Commune`, `IsCustomer`, `IsContractor`, JWT |
| **G2 — Prestataire** | Profils + Services | `Prestataire`, `ServiceOffre`, `CategorieService` |

Cette dépendance est **strictement acyclique** (G1 → G2 → G3), évitant les problèmes d'importation circulaire dans Django.

---

## 1.4 Outils et Technologies Utilisés

### 1.4.1 Backend

| Technologie | Version | Rôle dans le module G3 |
|-------------|---------|------------------------|
| **Python** | 3.12 | Langage de programmation |
| **Django** | 6.0.3 | Framework web MVC |
| **Django REST Framework** | 3.15 | Construction de l'API REST |
| **PostgreSQL** | 17 | SGBD (ArrayField, UUID, indexes) |
| **drf-spectacular** | 0.28 | Documentation OpenAPI/Swagger |

### 1.4.2 Concepts Techniques Clés

- **Machine à états** (*Finite State Machine*) : le champ `statut` de la commande suit un automate à 6 états avec des transitions conditionnelles.
- **Soft delete** : l'annulation d'une commande ne supprime pas l'enregistrement mais modifie le statut en `annulee`, préservant l'historique.
- **Système de propositions** (*bidding*) : contrainte d'unicité `UNIQUE(commande, prestataire)` empêchant un prestataire de soumettre deux offres sur la même commande.
- **Audit trail** : chaque transition de statut génère automatiquement une entrée `SuiviCommande`.

### 1.4.3 Outils de Développement

| Outil | Usage |
|-------|-------|
| **Git** | Gestion de version |
| **Git Flow** | Branches `feature/G3-*` |
| **Swagger UI** | Test interactif des 13+ endpoints |
| **Django Admin** | Back-office avec inlines |
| **VS Code** | IDE |

### 1.4.4 Méthodologie de Travail

| Phase | Durée | Activités |
|-------|-------|-----------|
| **Sprint 0** | Semaine 1 | Conception MCD/MLD, définition de la machine à états |
| **Sprint 1** | Semaines 2-3 | Modèles (Demandeur, Commande, Proposition), migrations |
| **Sprint 2** | Semaines 4-5 | Workflow complet, suivi, recherche, favoris |
| **Sprint 3** | Semaines 6-7 | Tests, intégration G2, documentation |

---

## 1.5 Conclusion du Chapitre

Ce chapitre a positionné le module Commandes (G3) dans le contexte plus large de la plateforme de services locaux. Notre module adresse le besoin critique de **formaliser la transaction** entre demandeurs et prestataires : de la création de la commande à l'achèvement du travail, en passant par le système de propositions et le suivi chronologique. Le choix technique de Django/DRF/PostgreSQL, combiné à une machine à états et un système d'audit trail, offre un cadre robuste pour implémenter cette logique métier complexe.

Le chapitre suivant présentera l'**analyse et la conception** détaillées du module.

---

> **Références :**
> - Django Software Foundation. (2024). *Django Documentation*. https://docs.djangoproject.com/
> - PostgreSQL Global Development Group. (2024). *PostgreSQL 17 Documentation*.
> - Harel, D. (1987). *Statecharts: A Visual Formalism for Complex Systems*. Science of Computer Programming.
