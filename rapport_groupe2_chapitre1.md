# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 2 — Module Prestataire (Service Provider)

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 2** dans le cadre du projet de fin d'études « Smart Local Platform for Service Providers ». Notre module est responsable de la **gestion complète des profils prestataires**, incluant la publication de services, la gestion des disponibilités, la soumission de documents de vérification et le workflow de validation par l'administrateur.

Ce premier chapitre situe le projet dans son contexte général, identifie la problématique à laquelle il répond, et présente les outils technologiques utilisés.

---

## 1.2 Contexte et Problématique

### 1.2.1 Contexte Local

Dans la wilaya de Tiaret, comme dans la plupart des régions algériennes hors grandes métropoles, le marché des services locaux (plomberie, électricité, peinture, cours à domicile, etc.) reste largement **informel et désorganisé**. Les demandeurs de services s'appuient principalement sur le **bouche-à-oreille**, les réseaux sociaux non structurés et les annonces papier pour trouver un prestataire.

### 1.2.2 Problématique Identifiée

Cette situation engendre plusieurs problèmes :

1. **Absence de visibilité** : des prestataires compétents et certifiés restent invisibles faute de canal de promotion structuré.
2. **Manque de confiance** : les demandeurs ne disposent d'aucun mécanisme de vérification des qualifications du prestataire.
3. **Inefficacité géographique** : aucun filtrage par zone de couverture n'est disponible, ce qui génère des déplacements inutiles.
4. **Absence de standardisation** : pas de catalogue de services normalisé avec prix indicatifs.

### 1.2.3 Objectif du Module Prestataire (G2)

Notre module vise à résoudre ces problèmes en offrant :

| Fonction | Problème adressé |
|----------|-----------------|
| Profil prestataire structuré | Visibilité professionnelle |
| Catégories de services trilingues | Standardisation du catalogue |
| Système de vérification admin | Confiance et crédibilité |
| Zones couvertes (ArrayField) | Filtrage géographique |
| Gestion des disponibilités | Planification efficace |

---

## 1.3 Présentation Globale du Projet

### 1.3.1 Architecture Modulaire

Le projet est développé par **11 groupes** travaillant en parallèle, chaque groupe étant responsable d'un module fonctionnel. Le module Prestataire (G2) s'intègre dans l'architecture globale comme suit :

```mermaid
graph TD
    G1["G1 : Core / Auth"]
    G2["G2 : Prestataire ★"]
    G3["G3 : Commandes"]
    G4["G4 : Avis"]
    G5["G5 : Messagerie"]
    G6["G6 : IA"]

    G1 -->|"Utilisateur + Permissions"| G2
    G2 -->|"Services + Profils"| G3
    G2 -->|"Profils"| G4
    G2 -->|"Profils"| G5
    G2 -->|"Données"| G6

    style G2 fill:#4CAF50,stroke:#333,stroke-width:3px,color:#fff
```

### 1.3.2 Dépendances avec le Groupe 1

Notre module dépend directement du **Groupe 1 (Auth)** pour :

- **Modèle `Utilisateur`** : le prestataire est lié via `OneToOneField` à l'utilisateur ayant le rôle `contractor`.
- **Permissions DRF** : nous utilisons `IsContractor` et `IsAdminRole` (définis par G1) pour sécuriser nos endpoints.
- **JWT** : toutes les requêtes authentifiées passent par le système JWT de G1.

---

## 1.4 Outils et Technologies Utilisés

### 1.4.1 Backend

| Technologie | Version | Rôle dans le module G2 |
|-------------|---------|------------------------|
| **Python** | 3.12 | Langage de programmation |
| **Django** | 6.0.3 | Framework web MVC |
| **Django REST Framework** | 3.15 | Construction de l'API REST |
| **PostgreSQL** | 17 | SGBD relationnel (ArrayField, UUID) |
| **drf-spectacular** | 0.28 | Documentation OpenAPI/Swagger |

### 1.4.2 PostgreSQL — Fonctionnalités Avancées

Notre module exploite des fonctionnalités spécifiques à PostgreSQL :

- **`ArrayField`** : permet de stocker directement les `certifications` (TEXT[]) et `communes_couvertes` (INTEGER[]) dans le modèle `Prestataire`, évitant des tables de jointure supplémentaires.
- **UUID** : toutes nos clés primaires utilisent des UUID (`gen_random_uuid()`) pour la sécurité et la scalabilité.
- **Indexes** : index B-tree sur `est_verifie`, `id_utilisateur`, `est_disponible` pour les requêtes fréquentes.

### 1.4.3 Outils de Développement

| Outil | Usage |
|-------|-------|
| **Git** | Gestion de version |
| **Git Flow** | Stratégie de branches (`feature/G2-*`) |
| **Swagger UI** | Test interactif des endpoints |
| **Django Admin** | Interface d'administration back-office |
| **VS Code** | IDE de développement |

### 1.4.4 Méthodologie de Travail

Le développement suit une approche **Agile simplifiée** sur 7 semaines :

| Phase | Durée | Activités |
|-------|-------|-----------|
| **Sprint 0** | Semaine 1 | Conception MCD/MLD, revue du contrat d'interface avec G1 |
| **Sprint 1** | Semaines 2-3 | Modèles + migrations, sérialiseurs, endpoints CRUD |
| **Sprint 2** | Semaines 4-5 | Disponibilités, documents, workflow vérification admin |
| **Sprint 3** | Semaines 6-7 | Tests, intégration avec G3/G4, documentation |

---

## 1.5 Conclusion du Chapitre

Ce chapitre a présenté le contexte dans lequel s'inscrit le module Prestataire : une plateforme de services locaux pour la wilaya de Tiaret, répondant au besoin de structurer et professionnaliser le marché informel des prestations de services. Le choix de Django, PostgreSQL et DRF offre une base technique solide pour implémenter les fonctionnalités requises (profils, services, disponibilités, vérification), tout en s'intégrant harmonieusement dans l'architecture modulaire multi-groupes du projet.

Le chapitre suivant présentera l'**analyse et la conception** détaillées du module, avec les modèles conceptuels et logiques de données.

---

> **Références :**
> - Django Software Foundation. (2024). *Django Documentation*. https://docs.djangoproject.com/
> - PostgreSQL Global Development Group. (2024). *PostgreSQL 17 Documentation — Array Types*.
> - Tom Christie et al. (2024). *Django REST Framework Documentation*. https://www.django-rest-framework.org/
