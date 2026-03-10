# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 8 — Module Recherche Intelligente (Intelligent Search)

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 8** dans le cadre du projet « Smart Local Platform for Service Providers ». Notre mission consiste à développer le **Système de Recherche Intelligente**, véritable cœur de l'expérience utilisateur, permettant aux demandeurs de trouver rapidement et précisément les services et prestataires adaptés à leurs besoins.

Contrairement aux autres modules centrés sur la création et la modification de données (CRUD), le module G8 se concentre exclusivement sur l'**interrogation avancée, l'agrégation et le filtrage** de données provenant de l'ensemble du système (Groupes 1 à 4).

---

## 1.2 Contexte et Problématique

### 1.2.1 Problématique de la Recherche Classique

Dans de nombreuses plateformes basiques, la recherche se limite à des requêtes SQL `LIKE '%mot%'`. Cette approche pose plusieurs problèmes majeurs :

1. **Intolérance aux fautes de frappe** : un utilisateur cherchant « plombier » ne trouvera pas un service intitulé « plomberie ».
2. **Ignorance de la pertinence (Ranking)** : les résultats ne sont pas triés selon la correspondance avec la recherche.
3. **Lenteur (Performances)** : le `LIKE` empêche l'utilisation d'index B-Tree classiques, entraînant un balayage complet de la table (Full Table Scan), ce qui devient très lent à mesure que la base grandit.
4. **Complexité multi-critères** : les utilisateurs veulent combiner du texte, un prix maximum, une zone géographique et une note minimale (avis).

### 1.2.2 Objectif du Module Recherche (G8)

Notre module résout ces contraintes grâce à un moteur de recherche natif ultra-performant offrant :

- **Full-Text Search (FTS)** : recherche sémantique avec gestion des racines des mots (stemming) et suppression des mots de liaison (stopwords).
- **Tolérance aux erreurs (Fuzzy Matching)** : suggestions et recherches basées sur les trigrammes.
- **Filtrage Complexe** : requêtes croisant tableaux PostgreSQL (ArrayField pour les communes), tables multiples (Services, Prestataires, Avis) et agrégations spatiales.
- **Performance** : indexation avancée (GIN) garantissant des temps de réponse sous les 200ms pour des milliers de services.

---

## 1.3 Architecture et Dépendances

### 1.3.1 Rôle Central du Groupe 8

Le Groupe 8 agit comme un **agrégateur en lecture seule**. Nous ne concevons **aucune nouvelle table**. Nous exploitons de manière optimisée les tables créées par les autres groupes :

| Groupe Source | Tables / Données | Usage dans la Recherche |
|---------------|------------------|-------------------------|
| **Groupe 1** (Auth) | `commune`, `wilaya` | Filtrage géographique strict |
| **Groupe 2** (Prestataire) | `service_offre`, `prestataire`, `categorie` | Cœur de cible textuelle (titre, description) |
| **Groupe 3** (Commandes) | `commande` | Pondération (plus un prestataire a de commandes, meilleur est son ranking) |
| **Groupe 4** (Avis) | `avis` | Filtrage et tri par `note_moyenne` |

---

## 1.4 Outils et Technologies Utilisés

Pour éviter d'alourdir l'infrastructure avec des moteurs externes coûteux en RAM (comme Elasticsearch), nous exploitons toute la puissance du moteur de base de données existant.

### 1.4.1 PostgreSQL 17 — Le Moteur de Recherche

| Fonctionnalité PG | Description de l'usage |
|-------------------|------------------------|
| **`pg_trgm`** | Extension pour la similarité de chaînes (trigrammes) utilisée pour l'autocomplétion et la détection de fautes de frappe. |
| **`to_tsvector` & `to_tsquery`** | Fonctions natives pour transformer les textes en vecteurs cherchables et parser la requête utilisateur. |
| **`ts_rank`** | Algorithme de calcul de la pertinence (TF-IDF) pour trier les résultats. |
| **Index GIN** | Index Inversé Généralisé (Generalized Inverted Index) pour rendre les requêtes vectorielles foudroyantes. |
| **Array Operators (`@>`)** | Pour vérifier si le prestataire couvre la commune demandée (`communes_couvertes @> ARRAY[id]`). |

### 1.4.2 Django & Django REST Framework

- **`django.contrib.postgres.search`** : module natif de Django exposant les API `SearchVector`, `SearchQuery`, `SearchRank` et `TrigramSimilarity` de PostgreSQL.
- **`django-filter`** : bibliothèque pour industrialiser les paramètres de filtres via l'URL (`?prix_max=5000&categorie=xxx`).
- **Subqueries et Annotations** : `Avg('prestataire__utilisateur__avis_recus__note')` pour calculer les moyennes "à la volée" conjointement avec la recherche texte.

---

## 1.5 Conclusion du Chapitre

Ce chapitre a justifié la nécessité d'un module de recherche intelligent au-delà d'un simple filtre textuel. En faisant le choix de mutualiser l'écosystème avec PostgreSQL sans ajouter d'outils externes (tels qu'Elasticsearch ou Meilisearch), le Groupe 8 garantit des performances de pointe tout en facilitant le déploiement.

Le chapitre suivant détaillera la méthodologie d'analyse pour ces requêtes complexes et les cas d'utilisation liés à la recherche.
