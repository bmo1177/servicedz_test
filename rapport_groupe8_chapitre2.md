# Chapitre II : Analyse et Conception du Moteur de Recherche

## Groupe 8 — Module Recherche Intelligente (Intelligent Search)

---

## 2.1 Introduction

Ce chapitre présente la conception conceptuelle et logique du système de recherche. Étant donné que le **Groupe 8 ne crée aucune table permanente**, la conception de données se substitue par une **conception de graphes de requêtes** et de **vues logiques d'API**. Nous allons modéliser les cas d'utilisation et les flux d'interactions de la recherche.

---

## 2.2 Analyse des Besoins Fonctionnels

### 2.2.1 Acteurs

| Acteur | Rôle dans la recherche |
|--------|------------------------|
| **Demandeur (Utilisateur)** | Principal consommateur de l'API. Recherche des services pour combler un besoin. |
| **Visiteur (Anonyme)** | Peut rechercher des services mais sans finaliser de réservation. |

### 2.2.2 Diagramme de Cas d'Utilisation

```mermaid
graph LR
    actor D as Demandeur/Visiteur

    subgraph "Module Recherche Intelligente G8"
        UC1("Recherche Plein Texte de Services")
        UC2("Filtrage Multi-Critères")
        UC3("Recherche par Prestataire")
        UC4("Autocomplétion (Suggestions sous la frappe)")
    end

    D --> UC1
    D --> UC2
    D --> UC3
    D --> UC4

    UC2 -.->|etend| UC1
```

### 2.2.3 Détail des Besoins de Recherche

| ID | Description Fonctionnelle | Critères Cibles |
|----|---------------------------|-----------------|
| **BF-81** | **Recherche Globale de Services** | Requête textuelle (Full-Text) sur `titre` et `description` des `service_offre`. |
| **BF-82** | **Filtrage Croisé** | Pouvoir croiser : Zone Géo (Commune du cluster G1/G2), Prix (<X DZD), Catégorie (ID), Disponibilité. |
| **BF-83** | **Triage Intelligent** | Trier par : Pertinence (Rank Textuel), Note moyenne (desc), Prix (asc/desc), Plus récents. |
| **BF-84** | **Recherche de Profils** | Retrouver un prestataire précis via l'alias ou `nom_entreprise` avec tolérance aux erreurs (Trigrammes). |

---

## 2.3 Modélisation des Interactions et Flux

### 2.3.1 Diagramme de Séquence : Cas de l'Autocomplétion + Recherche

Ce diagramme illustre l'interaction ultra-réactive attendue lors de l'utilisation de l'application (Web ou Mobile).

```mermaid
sequenceDiagram
    actor D as Demandeur
    participant APP as App (Frontend/Mobile)
    participant API as API G8 (DRF)
    participant DB as PostgreSQL (pg_trgm & FTS)

    D->>APP: Tape "Plomb"
    APP->>API: GET /api/search/autocomplete/?q=Plomb
    API->>DB: Trigram Similarity sur Categories & Services
    DB-->>API: Suggestions (Catégorie "Plomberie", etc.)
    API-->>APP: JSON (Suggestions rapides)
    APP-->>D: Affiche "Plomberie"
    
    D->>APP: Clique ou tape Entrée
    APP->>API: GET /api/search/services/?q=Plomberie&commune=3101
    API->>DB: Full-Text Search + Filtres Array(Commune) + Aggregation(Avis)
    Note over DB: Index GIN utilisé<br/>Rank calculé<br/>Notes calculées
    DB-->>API: Liste des Services liés
    API-->>APP: JSON paginé (20 résultats)
    APP-->>D: Affichage des cartes Services triées
```

---

## 2.4 Ingénierie des Données (Logique et Fictive)

Puisque nous n'avons pas de Modèle Conceptuel de Données classique, nous définissons une **Vue Logique (Database View Contextuelle)** qui rassemble virtuellement toutes les informations nécessaires à l'API.

### 2.4.1 Vue Logique Fictive (SearchServiceDTO)

L'objet retourné au client est une composition complexe générée à la volée.

```mermaid
erDiagram
    SEARCH_RESULT_DTO {
        uuid id_offre "Extrait de SERVICE_OFFRE"
        string titre "Extrait de SERVICE_OFFRE"
        string description "Extrait de SERVICE_OFFRE"
        int prix_dzd "Extrait de SERVICE_OFFRE"
        float rank "Calcule par ts_rank"
        
        string prestataire_nom "Extrait de PRESTATAIRE"
        boolean prestataire_verifie "Extrait de PRESTATAIRE"
        
        string categorie_nom "Extrait de CATEGORIE_SERVICE"
        
        float note_moyenne "Agrege de AVIS (AVG)"
        int nombre_avis "Agrege de AVIS (COUNT)"
    }
```

### 2.4.2 Stratégie des Index PostgreSQL (GIN)

Pour que la composition ci-dessus s'exécute en une fraction de seconde, la stratégie d'indexation est primordiale. L'analyse conduit aux index suivants à embarquer via les migrations Django :

1. **Index Trigram (Fuzzy Search)** sur `prestataire.nom_entreprise` :
   *Permet la recherche ultra-rapide avec `LIKE` ou `SIMILARITY()`, sans avoir besoin que les racines des mots correspondent exactement.*
   
2. **Index GIN Full-Text** sur une combinaison pondérée :
   *`titre` du service a un poids A (très fort).*
   *`description` du service a un poids B (moyen).*

3. **Index B-Tree Multi-colonnes** :
   *Sur les champs de filtrage fréquents comme `(id_categorie, est_disponible, prix_dzd)`.*

---

## 2.5 Conception Technique des Filtres API

La mécanique de filtrage pour DRF est mappée de la façon suivante :

| Paramètre URL | Champ BD cible | Opérateur ORM Django | Outil PG utilisé |
|---------------|----------------|----------------------|------------------|
| `?q=text` | titre, description | `search` | `SearchVector` + `ts_rank` |
| `?commune_id=5` | communes_couvertes | `contains` | Array `@>` |
| `?min_price=1000` | prix_dzd | `gte` | B-Tree |
| `?categorie=UUID` | id_categorie | `exact` | B-Tree |
| `?min_rating=4` | note_moyenne (aggr) | `gte` | Subquery / Having |
| `?sort=price` | prix_dzd | `order_by` | B-Tree |

---

## 2.6 Conclusion du Chapitre

Ce chapitre a permis de cartographier la stratégie d'interrogation. Le défi du Groupe 8 n'est pas le stockage de l'information, mais l'extraction intelligente et transversale des données hébergées par les autres groupes. Le design repose sur des vecteurs de recherche textuelle, des trigrammes, et des agrégations "à la volée" (Notes Moyennes) en s'appuyant lourdement sur l'architecture robuste de PostgreSQL.

Le chapitre suivant exposera le code source, les requêtes SQL générées via l'ORM Django, et le design exact des URL de notre API.
