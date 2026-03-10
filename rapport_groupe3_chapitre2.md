# Chapitre II : Analyse et Conception du Module Commandes

## Groupe 3 — Module Demandeur & Commandes

---

## 2.1 Introduction

Ce chapitre présente la phase d'analyse et de conception du module Commandes. Nous y formalisons les besoins fonctionnels via des diagrammes UML (cas d'utilisation, séquence, machine à états), puis modélisons la structure des données selon la méthode MERISE (MCD, MLD). L'accent est mis sur le **cycle de vie de la commande** et le **système de propositions**, qui constituent le cœur de notre module.

---

## 2.2 Analyse des Besoins Fonctionnels

### 2.2.1 Acteurs du Module

| Acteur | Description | Actions principales |
|--------|-------------|---------------------|
| **Demandeur** | Utilisateur avec rôle `customer` | Créer profil, créer/gérer commandes, accepter propositions, gérer favoris |
| **Prestataire** | Utilisateur avec rôle `contractor` | Consulter commandes ouvertes, soumettre propositions, mettre à jour statut |
| **Visiteur** | Non authentifié | Rechercher des services (public) |

### 2.2.2 Diagramme de Cas d'Utilisation

```mermaid
graph LR
    subgraph Acteurs
        D["Demandeur"]
        P["Prestataire"]
        V["Visiteur"]
    end

    subgraph "Module Commandes G3"
        UC1["Creer profil demandeur"]
        UC2["Creer une commande"]
        UC3["Consulter ses commandes"]
        UC4["Modifier une commande"]
        UC5["Annuler une commande"]
        UC6["Consulter les propositions"]
        UC7["Accepter une proposition"]
        UC8["Suivre le statut"]
        UC9["Gerer ses favoris"]
        UC10["Rechercher des services"]
        UC11["Soumettre une proposition"]
        UC12["Mettre a jour le statut"]
        UC13["Consulter commandes ouvertes"]
    end

    D --> UC1
    D --> UC2
    D --> UC3
    D --> UC4
    D --> UC5
    D --> UC6
    D --> UC7
    D --> UC8
    D --> UC9
    D --> UC10

    P --> UC10
    P --> UC11
    P --> UC12
    P --> UC13

    V --> UC10
```

### 2.2.3 Besoins Fonctionnels Détaillés

| ID | Besoin | Priorité | Description |
|----|--------|----------|-------------|
| BF-01 | Inscription demandeur | Haute | Créer profil avec communes favorites |
| BF-02 | Création de commande | Haute | Formulaire complet (titre, description, budget, date, photos) |
| BF-03 | Système de propositions | Haute | Prestataires soumettent des offres (prix, message) |
| BF-04 | Acceptation de proposition | Haute | Accepter une offre → affecter prestataire + refuser les autres |
| BF-05 | Workflow de statut | Haute | Machine à états : demandée → acceptée → en_cours → terminée |
| BF-06 | Suivi chronologique | Haute | Historique complet de chaque changement de statut |
| BF-07 | Soft delete | Moyenne | Annulation = changement de statut, pas de suppression |
| BF-08 | Recherche multicritère | Moyenne | Filtrage par mot-clé, catégorie, commune, prix |
| BF-09 | Favoris | Basse | Sauvegarder prestataires et services préférés |

---

## 2.3 Diagrammes de Séquence

### 2.3.1 Cycle de Vie Complet d'une Commande

```mermaid
sequenceDiagram
    actor D as Demandeur
    participant API as API DRF
    participant DB as PostgreSQL
    actor P as Prestataire

    D->>API: POST /api/commandes/
    Note over API: Validation + IsCustomer
    API->>DB: INSERT commande (statut=demandee)
    API->>DB: INSERT suivi_commande
    DB-->>API: OK
    API-->>D: 201 Commande creee

    P->>API: GET /api/commandes/ (statut=demandee)
    API->>DB: SELECT commandes ouvertes
    DB-->>API: Liste
    API-->>P: Commandes disponibles

    P->>API: POST /api/commandes/{id}/propositions/
    Note over API: Verifie unicite (commande+prestataire)
    API->>DB: INSERT proposition
    DB-->>API: OK
    API-->>P: 201 Proposition soumise

    D->>API: GET /api/commandes/{id}/
    API->>DB: SELECT commande + propositions
    DB-->>API: Donnees
    API-->>D: Details + liste propositions

    D->>API: PUT /api/commandes/{id}/accept-proposition/
    Note over API: 1. Accepte la proposition choisie
    Note over API: 2. Refuse toutes les autres
    Note over API: 3. Affecte le prestataire
    API->>DB: UPDATE proposition (acceptee)
    API->>DB: UPDATE autres (refusees)
    API->>DB: UPDATE commande (statut=acceptee, prestataire)
    API->>DB: INSERT suivi_commande
    DB-->>API: OK
    API-->>D: 200 Proposition acceptee

    P->>API: PUT /api/commandes/{id}/status/ {statut: en_cours}
    API->>DB: UPDATE commande + INSERT suivi
    DB-->>API: OK
    API-->>P: 200 Statut mis a jour

    P->>API: PUT /api/commandes/{id}/status/ {statut: terminee}
    API->>DB: UPDATE commande + INSERT suivi
    DB-->>API: OK
    API-->>P: 200 Travail termine
```

### 2.3.2 Diagramme de Séquence : Recherche de Services

```mermaid
sequenceDiagram
    actor V as Visiteur
    participant API as API DRF
    participant DB as PostgreSQL

    V->>API: GET /api/search/?q=plomberie&commune=14&prix_max=5000
    Note over API: AllowAny (public)
    API->>DB: SELECT service_offre<br/>WHERE titre ILIKE '%plomberie%'<br/>AND communes_couvertes @> '{14}'<br/>AND prix_dzd <= 5000
    DB-->>API: Resultats filtrés
    API-->>V: Liste de services
```

---

## 2.4 Machine à États : Cycle de Vie de la Commande

### 2.4.1 Diagramme d'États

```mermaid
stateDiagram-v2
    [*] --> demandee : Creation par le demandeur
    demandee --> acceptee : Proposition acceptee
    demandee --> annulee : Annulation par demandeur
    demandee --> refusee : Refus global
    acceptee --> en_cours : Debut du travail (prestataire)
    acceptee --> annulee : Annulation
    en_cours --> terminee : Travail complete
    en_cours --> annulee : Annulation
    terminee --> [*]
    annulee --> [*]
    refusee --> [*]
```

### 2.4.2 Table de Transitions

| État actuel | Événement | Nouvel état | Acteur autorisé | Action système |
|-------------|-----------|-------------|-----------------|----------------|
| — | Création | `demandee` | Demandeur | INSERT commande + INSERT suivi |
| `demandee` | Acceptation proposition | `acceptee` | Demandeur | UPDATE proposition + UPDATE commande + INSERT suivi |
| `acceptee` | Début travail | `en_cours` | Prestataire | UPDATE commande + INSERT suivi |
| `en_cours` | Achèvement | `terminee` | Prestataire | UPDATE commande + INSERT suivi |
| `demandee/acceptee/en_cours` | Annulation | `annulee` | Demandeur ou Prestataire | UPDATE commande + INSERT suivi |
| `demandee` | Refus | `refusee` | Demandeur | UPDATE commande + INSERT suivi |

**Propriétés de l'automate :**
- **6 états** : demandee, acceptee, en_cours, terminee, annulee, refusee.
- **3 états terminaux** : terminee, annulee, refusee (pas de transition sortante).
- **Chaque transition** génère automatiquement une entrée `SuiviCommande` avec le statut, un commentaire et l'utilisateur responsable.

---

## 2.5 Modélisation des Données (MERISE)

### 2.5.1 Modèle Conceptuel de Données (MCD)

Le MCD couvre les **5 entités** du module Commandes et leurs relations avec les modules G1 et G2 :

```mermaid
erDiagram
    UTILISATEUR {
        uuid id PK
        varchar email UK
        enum role
    }

    PRESTATAIRE {
        uuid id PK
        uuid utilisateur_id FK
    }

    CATEGORIE_SERVICE {
        uuid id PK
        varchar nom_fr
    }

    SERVICE_OFFRE {
        uuid id PK
        uuid prestataire_id FK
    }

    COMMUNE {
        int id PK
        varchar nom_fr
    }

    DEMANDEUR {
        uuid id PK
        uuid utilisateur_id FK
        array communes_favoris
    }

    COMMANDE {
        uuid id PK
        uuid demandeur_id FK
        uuid prestataire_id FK
        uuid categorie_id FK
        int commune_id FK
        varchar titre
        text description
        enum statut
        int budget_dzd
        text adresse_detaillee
        date date_souhaitee
        time heure_souhaitee
        array photos
    }

    PROPOSITION {
        uuid id PK
        uuid commande_id FK
        uuid prestataire_id FK
        int prix_propose_dzd
        text message
        enum statut
    }

    SUIVI_COMMANDE {
        uuid id PK
        uuid commande_id FK
        varchar statut
        text commentaire
        timestamp date_heure
        uuid par_utilisateur FK
    }

    FAVORIS {
        uuid id PK
        uuid demandeur_id FK
        uuid prestataire_id FK
        uuid service_id FK
    }

    UTILISATEUR ||--o| DEMANDEUR : "est demandeur"
    DEMANDEUR ||--o{ COMMANDE : "cree"
    PRESTATAIRE ||--o{ COMMANDE : "execute"
    CATEGORIE_SERVICE ||--o{ COMMANDE : "concerne"
    COMMUNE ||--o{ COMMANDE : "localisee dans"
    COMMANDE ||--o{ PROPOSITION : "recoit"
    PRESTATAIRE ||--o{ PROPOSITION : "soumet"
    COMMANDE ||--o{ SUIVI_COMMANDE : "suivi par"
    UTILISATEUR ||--o{ SUIVI_COMMANDE : "effectue"
    DEMANDEUR ||--o{ FAVORIS : "sauvegarde"
    PRESTATAIRE ||--o{ FAVORIS : "est favori de"
    SERVICE_OFFRE ||--o{ FAVORIS : "est favori de"
```

**Cardinalités clés :**
- Un `DEMANDEUR` crée **0 à N** commandes.
- Une `COMMANDE` a **0 ou 1** prestataire assigné (nullable jusqu'à acceptation).
- Une `COMMANDE` reçoit **0 à N** propositions.
- Contrainte `UNIQUE(commande, prestataire)` sur `PROPOSITION` : un prestataire par commande.
- Contrainte `UNIQUE(demandeur, prestataire, service)` sur `FAVORIS`.

### 2.5.2 Modèle Logique de Données (MLD)

```
DEMANDEUR (id_demandeur, id_utilisateur, communes_favoris[], created_at)
    PK: id_demandeur (UUID)
    FK: id_utilisateur → UTILISATEUR(id_utilisateur) [UNIQUE, ON DELETE CASCADE]

COMMANDE (id_commande, id_demandeur, id_prestataire, id_categorie, id_commune,
          titre, description, statut, budget_dzd, adresse_detaillee,
          date_souhaitee, heure_souhaitee, photos[], created_at, updated_at)
    PK: id_commande (UUID)
    FK: id_demandeur → DEMANDEUR(id_demandeur) [ON DELETE CASCADE]
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [nullable, ON DELETE SET NULL]
    FK: id_categorie → CATEGORIE_SERVICE(id_categorie) [nullable]
    FK: id_commune → COMMUNE(id) [nullable]
    statut ∈ {'demandee', 'acceptee', 'en_cours', 'terminee', 'annulee', 'refusee'}
    INDEX: (id_demandeur), (id_prestataire), (statut), (created_at DESC)

PROPOSITION (id_proposition, id_commande, id_prestataire, prix_propose_dzd,
             message, statut, created_at)
    PK: id_proposition (UUID)
    FK: id_commande → COMMANDE(id_commande) [ON DELETE CASCADE]
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [ON DELETE CASCADE]
    UK: (id_commande, id_prestataire)
    statut ∈ {'en_attente', 'acceptee', 'refusee'}

SUIVI_COMMANDE (id_suivi, id_commande, statut, commentaire, date_heure, par_utilisateur)
    PK: id_suivi (UUID)
    FK: id_commande → COMMANDE(id_commande) [ON DELETE CASCADE]
    FK: par_utilisateur → UTILISATEUR(id_utilisateur) [nullable, ON DELETE SET NULL]
    INDEX: (id_commande)

FAVORIS (id_favoris, id_demandeur, id_prestataire, id_service, created_at)
    PK: id_favoris (UUID)
    FK: id_demandeur → DEMANDEUR(id_demandeur) [ON DELETE CASCADE]
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [nullable, ON DELETE CASCADE]
    FK: id_service → SERVICE_OFFRE(id_offre) [nullable, ON DELETE CASCADE]
    UK: (id_demandeur, id_prestataire, id_service)
```

### 2.5.3 Dictionnaire de Données

| Entité | Attribut | Type | Contrainte | Description |
|--------|----------|------|------------|-------------|
| **DEMANDEUR** | `id_demandeur` | UUID | PK | Identifiant unique |
| | `id_utilisateur` | UUID | FK, UNIQUE | Lien vers utilisateur |
| | `communes_favoris` | INTEGER[] | DEFAULT '{}' | Communes préférées |
| **COMMANDE** | `id_commande` | UUID | PK | Identifiant unique |
| | `titre` | VARCHAR(200) | NOT NULL | Titre de la demande |
| | `description` | TEXT | nullable | Description détaillée |
| | `statut` | VARCHAR(50) | DEFAULT 'demandee' | État du cycle de vie |
| | `budget_dzd` | INTEGER | nullable | Budget estimé en DZD |
| | `adresse_detaillee` | TEXT | nullable | Adresse d'intervention |
| | `date_souhaitee` | DATE | nullable | Date de la prestation |
| | `heure_souhaitee` | TIME | nullable | Heure de début |
| | `photos` | TEXT[] | DEFAULT '{}' | URLs des photos jointes |
| **PROPOSITION** | `prix_propose_dzd` | INTEGER | NOT NULL | Prix proposé par le prestataire |
| | `message` | TEXT | nullable | Message d'accompagnement |
| | `statut` | VARCHAR(50) | DEFAULT 'en_attente' | en_attente / acceptee / refusee |
| **SUIVI_COMMANDE** | `statut` | VARCHAR(50) | NOT NULL | Statut enregistré à cet instant |
| | `commentaire` | TEXT | nullable | Note explicative |
| | `date_heure` | TIMESTAMP | auto | Horodatage de la transition |
| **FAVORIS** | `id_prestataire` | UUID | nullable, FK | Prestataire favori |
| | `id_service` | UUID | nullable, FK | Service favori |

---

## 2.6 Conclusion du Chapitre

Ce chapitre a formalisé les besoins du module Commandes via l'analyse UML (cas d'utilisation, 2 diagrammes de séquence détaillés, machine à états à 6 états) et la modélisation MERISE (MCD à 10 entités incluant dépendances G1/G2, MLD, dictionnaire de données). Les éléments de conception clés sont :

- La **machine à états** du champ `statut` qui structure le cycle de vie complet de la commande.
- Le **système de propositions** avec contrainte d'unicité, permettant la mise en concurrence.
- Le **suivi chronologique** via `SuiviCommande`, fournissant un journal d'audit complet.
- Les **soft deletes** pour préserver l'intégrité des données historiques.

Le chapitre suivant présentera la **réalisation technique** du module.

---

> **Références :**
> - Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide*. Addison-Wesley.
> - Tardieu, H., Rochfeld, A., & Colletti, R. (1983). *La Méthode MERISE*. Éditions d'Organisation.
> - Harel, D. (1987). *Statecharts: A Visual Formalism for Complex Systems*. Science of Computer Programming.
