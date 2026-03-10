# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 11 — Module IA & Recommandations

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 11** dans le cadre du projet de fin d'études « Smart Local Platform for Service Providers ». Notre module est responsable de la **conception et du développement du moteur d'Intelligence Artificielle et de Recommandations**. 

Ce premier chapitre situe le projet dans son contexte général, identifie la problématique liée à l'expérience utilisateur, et présente les outils technologiques qui nous ont permis d'atteindre nos objectifs de personnalisation.

---

## 1.2 Contexte et Problématique

### 1.2.1 Contexte Utilisateur

Afin d'offrir une plateforme moderne concurrentielle (à l'image d'Uber ou Fiverr), il est impératif que les demandeurs et prestataires naviguent intuitivement dans un grand volume d'informations. Trouver le bon prestataire ou proposer un prix juste de réalisation de service nécessite souvent un effort cognitif coûteux et décourageant pour les nouveaux venus sur la plateforme.

### 1.2.2 Problématique Identifiée

Plusieurs dysfonctionnements limitent souvent le confort d'utilisation d'un annuaire classique :
1. **Surcharge cognitive :** L'utilisateur noyé face au choix de prestataires dans la même catégorie abandonne sa recherche.
2. **Incertitude tarifaire :** Les variations de prix aléatoires brident la création de commandes.
3. **Le "Cold Start" :** Les nouveaux prestataires n'ont pas de visibilité, tandis que les nouveaux utilisateurs ne savent pas où chercher.

### 1.2.3 Objectif du Module IA & Recommandations (G11)

Notre module résout ces problèmes et augmente l'engagement grâce à :

| Fonction | Problème adressé |
|----------|-----------------|
| Suggerer des services ciblés | Surcharge cognitive des catalogues |
| Prédire des tarifs via ML | Confiance et standardisation financière |
| Fallback par popularité (Trending) | Problème du "Cold Start" utilisateurs |
| Recommandation par proximité géographique | Rapidité de service / Déplacements minimisés |

---

## 1.3 Présentation Globale du Projet

### 1.3.1 Architecture Modulaire

Le projet est divisé entre 11 groupes. Le module d'IA interagit en lecture avec presque toutes les tables du projet pour déduire du contexte, créant une interdépendance prononcée :

```mermaid
graph TD
    G1["G1 : Core / Auth"]
    G2["G2 : Prestataire"]
    G3["G3 : Commandes"]
    G4["G4 : Avis"]
    G11["G11 : IA & Recomm. ★"]

    G1 -->|"Localisation"| G11
    G2 -->|"Mots-clés / Profils"| G11
    G3 -->|"Prix / Historique"| G11
    G4 -->|"Notes / Collaboratif"| G11

    style G11 fill:#9C27B0,stroke:#333,stroke-width:3px,color:#fff
```

### 1.3.2 Dépendances avec les autres Groupes

Pour produire des recommandations de haute qualité sans redondance structurelle, notre module s'appuie sur :
- **Groupe 1 (`commune`) :** Identifie la proximité géographique.
- **Groupe 2 (`service_offre`) :** Permet la recherche par description `SearchVector`.
- **Groupe 3 (`commande`) :** Injecte les montants budgétaires terminés pour l'apprentissage automatique `Scikit-Learn`.
- **Groupe 4 (`avis`) :** Fournit les données pour faire émerger des prestataires de qualité via le filtrage collaboratif.

---

## 1.4 Outils et Technologies Utilisés

### 1.4.1 Tech Stack Backend

| Technologie | Rôle dans le module G11 |
|-------------|------------------------|
| **Python 3.12** | Core logique IA & ML |
| **Django 6.0.3** | Moteur de gestion des requêtes, mapping ORM |
| **Django REST Framework** | Construction des APIs de recommandations |
| **PostgreSQL 17** | Jointures massives et recherche *Full Text Search* |
| **Scikit-Learn** | Bibliothèque scientifique pour machine learning (RandomForest) |
| **Joblib** | Persistance (sérialisation) du modèle entraîné `pkl` |

### 1.4.2 Logiques et Spécificités Base de Données

Afin de ne pas alourdir le schéma du projet, le module G11 :
- **N'ajoute que 2 tables métiers minimalistes :** `recommandation` et `ml_model_cache`.
- Exploite intensivement l'**ORM Django (Annotate, Aggregate, Count, Avg)** au lieu de charger des `pandas.Dataframes` qui pourraient surcharger la RAM du serveur web.

### 1.4.3 Méthodologie

Nous avons mis de côté le "Deep Learning" coûteux en temps au profit :
1. D'un **algorithme de filtrage hybride intra-SGBD** (rapide, robuste).
2. D'un **RandomForest** basique mais ré-entrainable, parfait pour du MVP.

---

## 1.5 Conclusion du Chapitre

Ce premier chapitre a clarifié l'ambition du module IA (G11) : servir de tremplin pour l'expérience globale en facilitant les interactions via des "Matching" personnalisés. En mixant des scripts en Python adossés aux forces de requêtage de PostgreSQL et de `scikit-learn`, le système se prémunit contre le "Cold Start" tout en tirant parti du riche set de données collectées par les autres groupes.

Le chapitre suivant traitera de l'**analyse et conception** des algorithmes, justifiant les choix de "Content-based", "Collaborative Filtering", "Popularity" et "Location".
