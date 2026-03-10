# Chapitre II : Analyse et Conception du Système

---

## 2.1 Introduction

La phase d'analyse et de conception constitue une étape charnière dans le cycle de développement logiciel. Elle consiste à formaliser les besoins fonctionnels et non fonctionnels, puis à produire des modèles abstraits du système servant de **contrat de développement** entre les groupes de travail.

Nous avons adopté une **approche hybride de modélisation** :

- **UML (Unified Modeling Language)** pour la modélisation des **traitements** : cas d'utilisation et diagrammes de séquence. UML, standardisé par l'OMG, offre un cadre sémantique riche pour décrire le comportement dynamique du système.
- **MERISE** pour la modélisation des **données** : Modèle Conceptuel de Données (MCD) et Modèle Logique de Données (MLD). MERISE reste la référence académique dans les universités francophones pour la conception des bases de données relationnelles.

Cette hybridation tire parti de la **richesse comportementale d'UML** et de la **rigueur structurelle de MERISE**.

---

## 2.2 Modélisation UML : Traitements et Interactions

### 2.2.1 Identification des Acteurs

| Acteur | Description | Niveau d'accès |
|--------|-------------|----------------|
| **Visiteur** | Utilisateur non authentifié | Consultation uniquement |
| **Demandeur** | Utilisateur inscrit cherchant un service | Recherche, réservation, avis, chat |
| **Prestataire** | Professionnel proposant ses services | Gestion profil, commandes, chat |
| **Administrateur** | Gestionnaire de la plateforme | Modération, CRUD complet, KPIs |

### 2.2.2 Diagramme de Cas d'Utilisation Global

```mermaid
graph LR
    subgraph Acteurs
        V["Visiteur"]
        D["Demandeur"]
        P["Prestataire"]
        A["Administrateur"]
    end

    subgraph "Cas d utilisation"
        UC1["Consulter le catalogue"]
        UC2["Rechercher un prestataire"]
        UC3["S inscrire / Se connecter"]
        UC4["Gerer son profil"]
        UC5["Creer une commande"]
        UC6["Laisser un avis"]
        UC7["Envoyer un message"]
        UC8["Gerer ses commandes"]
        UC9["Creer profil pro"]
        UC10["Gerer ses services"]
        UC11["Soumettre une proposition"]
        UC12["Gerer disponibilites"]
        UC13["Moderer utilisateurs"]
        UC14["Gerer categories"]
        UC15["Tableau de bord"]
        UC16["Verifier prestataires"]
        UC17["Accepter une proposition"]
        UC18["Gerer ses favoris"]
    end

    V --> UC1
    V --> UC2
    V --> UC3

    D --> UC1
    D --> UC2
    D --> UC4
    D --> UC5
    D --> UC6
    D --> UC7
    D --> UC8
    D --> UC17
    D --> UC18

    P --> UC4
    P --> UC9
    P --> UC10
    P --> UC11
    P --> UC7
    P --> UC12

    A --> UC13
    A --> UC14
    A --> UC15
    A --> UC16

    D -.->|"herite de"| V
    P -.->|"herite de"| V
    A -.->|"herite de"| D
```

**Lecture :** Les relations d'héritage (traits pointillés) indiquent que le Demandeur et le Prestataire héritent des cas d'utilisation du Visiteur, et que l'Administrateur dispose de l'ensemble des privilèges du Demandeur.

### 2.2.3 Diagramme de Séquence : Inscription Prestataire et Publication de Service

```mermaid
sequenceDiagram
    actor P as Prestataire
    participant WEB as Interface Web/Mobile
    participant API as API Django DRF
    participant DB as PostgreSQL
    
    P->>WEB: S inscrit (role = contractor)
    WEB->>API: POST /api/auth/register/
    API->>DB: INSERT utilisateur (role=contractor)
    DB-->>API: Utilisateur cree
    API-->>WEB: 201 Created + JWT
    WEB-->>P: Inscription reussie

    P->>WEB: Cree profil prestataire
    WEB->>API: POST /api/prestataire/register/
    Note over API: Verifie role = contractor
    API->>DB: INSERT prestataire
    DB-->>API: Profil cree
    API-->>WEB: 201 Created
    WEB-->>P: Profil prestataire cree

    P->>WEB: Ajoute un service
    WEB->>API: POST /api/prestataire/services/
    Note over API: IsContractor permission
    API->>DB: INSERT service_offre
    DB-->>API: Service cree
    API-->>WEB: 201 Created
    WEB-->>P: Service publie
```

### 2.2.4 Diagramme de Séquence : Cycle de Vie d'une Commande

```mermaid
sequenceDiagram
    actor D as Demandeur
    participant WEB as Interface Web/Mobile
    participant API as API Django DRF
    participant DB as PostgreSQL
    actor P as Prestataire

    D->>WEB: Cree une commande
    WEB->>API: POST /api/commandes/
    Note over API: Validation DRF + IsCustomer
    API->>DB: INSERT commande (statut=demandee)
    API->>DB: INSERT suivi_commande
    DB-->>API: Confirmation
    API-->>WEB: 201 Created
    WEB-->>D: Commande creee

    P->>WEB: Consulte commandes ouvertes
    WEB->>API: GET /api/commandes/?statut=demandee
    API->>DB: SELECT commandes
    DB-->>API: Liste
    API-->>WEB: Commandes JSON
    WEB-->>P: Affiche commandes

    P->>WEB: Soumet une proposition
    WEB->>API: POST /api/commandes/id/propositions/
    Note over API: Verifie unicite (commande+prestataire)
    API->>DB: INSERT proposition (statut=en_attente)
    DB-->>API: Proposition creee
    API-->>WEB: 201 Created
    WEB-->>P: Proposition soumise

    D->>WEB: Consulte les propositions
    WEB->>API: GET /api/commandes/id/
    API->>DB: SELECT avec propositions
    DB-->>API: Commande + propositions
    API-->>WEB: Details JSON
    WEB-->>D: Affiche propositions

    D->>WEB: Accepte une proposition
    WEB->>API: PUT /api/commandes/id/accept-proposition/
    Note over API: Accepte 1 + refuse les autres
    API->>DB: UPDATE proposition (acceptee)
    API->>DB: UPDATE commande (statut=acceptee, prestataire)
    API->>DB: INSERT suivi_commande
    DB-->>API: Confirmation
    API-->>WEB: 200 OK
    WEB-->>D: Proposition acceptee

    P->>WEB: Demarre le travail
    WEB->>API: PUT /api/commandes/id/status/ (en_cours)
    API->>DB: UPDATE commande + INSERT suivi
    DB-->>API: OK
    API-->>WEB: 200 OK

    P->>WEB: Termine le travail
    WEB->>API: PUT /api/commandes/id/status/ (terminee)
    API->>DB: UPDATE commande + INSERT suivi
    DB-->>API: OK
    API-->>WEB: 200 OK
    WEB-->>D: Commande terminee
```

**Analyse du workflow :**
1. **Création** : le demandeur crée une commande (statut `demandee`), une entrée de suivi est automatiquement générée.
2. **Propositions** : les prestataires soumettent des offres (prix, message). Contrainte d'unicité par couple `(commande, prestataire)`.
3. **Acceptation** : le demandeur accepte une proposition → la commande reçoit un prestataire assigné, les autres propositions sont refusées.
4. **Exécution** : le prestataire met à jour le statut (`en_cours` → `terminee`). Chaque changement est tracé dans `suivi_commande`.

---

## 2.3 Modélisation MERISE : Structure des Données

### 2.3.1 Architecture de Gestion des Rôles

Le système de contrôle d'accès repose sur une approche **ENUM** (type énuméré) intégrée directement dans l'entité `UTILISATEUR` :

- **Rôles fixés** : trois rôles mutuellement exclusifs — `admin`, `prestataire` (contractor), `demandeur` (customer) — couvrent l'ensemble des profils d'accès du système.
- **Contrôle applicatif** : une couche de permissions au niveau du code (classes DRF `BasePermission`) assure la granularité des droits d'accès par rôle.
- **Contraintes contextuelles** : certaines vérifications sont conditionnées par le contexte (ex. : un prestataire ne modifie que ses propres services).

**Justification du choix ENUM :**

| Critère | ENUM (choisi) | RBAC complet (4 tables) |
|---------|---------------|-------------------------|
| Complexité BD | 1 champ dans `utilisateur` | 4 tables (`role`, `permission`, `role_permission`, `utilisateur_role`) |
| Temps de développement | 2-3 jours | 7-10 jours |
| Adéquation au contexte | ✅ 3 rôles fixes, délai de 7 semaines | ⚠️ Sur-ingénierie pour ce périmètre |

Cette approche privilégie la simplicité et le pragmatisme tout en maintenant un niveau de sécurité adéquat grâce à la couche de permissions applicative.

```mermaid
graph TD
    subgraph "Modèle de Rôles ENUM"
        U["Utilisateur"]
        R["Rôle ENUM"]
        P["Permissions Applicatives"]
        RES["Ressource"]
        CTX["Contexte"]
    end

    U -->|"possède"| R
    R -->|"définit"| P
    P -->|"s applique à"| RES
    P -->|"conditionnée par"| CTX
```

### 2.3.2 Modèle Conceptuel de Données (MCD)

Le MCD ci-dessous couvre les entités des **Groupes 1, 2 et 3** :

```mermaid
erDiagram
    WILAYA {
        int id PK
        varchar code UK
        varchar nom_ar
        varchar nom_fr
    }

    COMMUNE {
        int id PK
        varchar code
        varchar nom_ar
        varchar nom_fr
        int wilaya_id FK
    }

    UTILISATEUR {
        uuid id PK
        varchar email UK
        varchar password_hash
        enum role "admin, contractor, customer"
        varchar nom
        varchar prenom
        varchar telephone
        varchar avatar_url
        boolean est_actif
        boolean est_staff
        boolean est_superuser
        timestamp date_inscription
    }

    PROFIL {
        uuid id PK
        uuid utilisateur_id FK
        text bio
        timestamp created_at
        int commune_id FK
    }

    CATEGORIE_SERVICE {
        uuid id PK
        varchar nom_fr
        varchar nom_ar
        varchar nom_en
        varchar icone
        boolean est_actif
    }

    PRESTATAIRE {
        uuid id PK
        uuid utilisateur_id FK
        varchar nom_entreprise
        text description
        int experience_annees
        boolean est_verifie
        int taux_reponse_minutes
        array certifications
        array communes_couvertes
    }

    SERVICE_OFFRE {
        uuid id PK
        uuid prestataire_id FK
        uuid categorie_id FK
        varchar titre
        text description
        int prix_dzd
        int duree_estimee_minutes
        boolean est_disponible
    }

    DISPONIBILITE {
        uuid id PK
        uuid prestataire_id FK
        int jour_semaine
        time heure_debut
        time heure_fin
        boolean est_disponible
    }

    DOCUMENT_PRESTATAIRE {
        uuid id PK
        uuid prestataire_id FK
        varchar type_document
        varchar fichier_url
        boolean est_verifie
        timestamp date_upload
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

    HISTORIQUE_CONNEXION {
        uuid id PK
        uuid utilisateur_id FK
        inet ip_adresse
        boolean succes
        timestamp timestamp
    }

    TOKEN_REINITIALISATION {
        uuid id PK
        uuid token UK
        timestamp expire_le
        boolean est_utilise
        uuid utilisateur_id FK
    }

    WILAYA ||--o{ COMMUNE : "contient"
    COMMUNE ||--o{ PROFIL : "localise"
    UTILISATEUR ||--|| PROFIL : "a un profil"
    UTILISATEUR ||--o| PRESTATAIRE : "est prestataire"
    UTILISATEUR ||--o| DEMANDEUR : "est demandeur"
    PRESTATAIRE ||--o{ SERVICE_OFFRE : "propose"
    CATEGORIE_SERVICE ||--o{ SERVICE_OFFRE : "categorise"
    PRESTATAIRE ||--o{ DISPONIBILITE : "a des creneaux"
    PRESTATAIRE ||--o{ DOCUMENT_PRESTATAIRE : "soumet"
    DEMANDEUR ||--o{ COMMANDE : "cree"
    PRESTATAIRE ||--o{ COMMANDE : "execute"
    CATEGORIE_SERVICE ||--o{ COMMANDE : "concerne"
    COMMUNE ||--o{ COMMANDE : "localisee dans"
    COMMANDE ||--o{ PROPOSITION : "recoit"
    PRESTATAIRE ||--o{ PROPOSITION : "soumet"
    COMMANDE ||--o{ SUIVI_COMMANDE : "suivi par"
    DEMANDEUR ||--o{ FAVORIS : "sauvegarde"
    PRESTATAIRE ||--o{ FAVORIS : "est favori"
    SERVICE_OFFRE ||--o{ FAVORIS : "est favori"
    UTILISATEUR ||--o{ HISTORIQUE_CONNEXION : "logs"
    UTILISATEUR ||--o{ TOKEN_REINITIALISATION : "requests"
    UTILISATEUR ||--o{ SUIVI_COMMANDE : "effectue"
```

### 2.3.3 Modèle Logique de Données (MLD)

#### Groupe 1 — Core / Authentification

```
UTILISATEUR (id_utilisateur, email, password, role, nom, prenom, telephone,
             avatar_url, est_actif, est_staff, est_superuser, date_inscription, last_login)
    PK: id_utilisateur (UUID)  |  UK: email
    role : ENUM ('admin', 'contractor', 'customer')

PROFIL (id_profil, utilisateur_id, bio, commune_id, created_at)
    PK: id_profil (UUID)
    FK: utilisateur_id -> UTILISATEUR(id_utilisateur) [OneToOne]
    FK: commune_id -> COMMUNE(id)

HISTORIQUE_CONNEXION (id_historique, utilisateur_id, ip_adresse, succes, timestamp)
    PK: id_historique (UUID)
    FK: utilisateur_id -> UTILISATEUR(id_utilisateur)

TOKEN_REINITIALISATION_MDP (id_token, token, expire_le, est_utilise, utilisateur_id)
    PK: id_token (UUID)  |  UK: token
    FK: utilisateur_id -> UTILISATEUR(id_utilisateur)

WILAYA (id, code, nom_ar, nom_fr)
    PK: id  |  UK: code

COMMUNE (id, wilaya_id, code, nom_ar, nom_fr)
    PK: id
    FK: wilaya_id -> WILAYA(id)
```

#### Groupe 2 — Prestataire (Service Provider)

```
CATEGORIE_SERVICE (id_categorie, nom_fr, nom_ar, nom_en, icone, est_actif)
    PK: id_categorie (UUID)

PRESTATAIRE (id_prestataire, utilisateur_id, nom_entreprise, description,
             experience_annees, est_verifie, taux_reponse_minutes,
             certifications[], communes_couvertes[], created_at, updated_at)
    PK: id_prestataire (UUID)
    FK: utilisateur_id -> UTILISATEUR(id_utilisateur) [OneToOne, UNIQUE]

SERVICE_OFFRE (id_offre, prestataire_id, categorie_id, titre, description,
               prix_dzd, duree_estimee_minutes, est_disponible, created_at)
    PK: id_offre (UUID)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire)
    FK: categorie_id -> CATEGORIE_SERVICE(id_categorie)

DISPONIBILITE (id_dispo, prestataire_id, jour_semaine, heure_debut, heure_fin, est_disponible)
    PK: id_dispo (UUID)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire)
    CHECK: jour_semaine BETWEEN 0 AND 6

DOCUMENT_PRESTATAIRE (id_document, prestataire_id, type_document, fichier_url,
                       est_verifie, date_upload)
    PK: id_document (UUID)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire)
```

#### Groupe 3 — Demandeur & Commandes

```
DEMANDEUR (id_demandeur, utilisateur_id, communes_favoris[], created_at)
    PK: id_demandeur (UUID)
    FK: utilisateur_id -> UTILISATEUR(id_utilisateur) [OneToOne, UNIQUE]

COMMANDE (id_commande, demandeur_id, prestataire_id, categorie_id, commune_id,
          titre, description, statut, budget_dzd, adresse_detaillee,
          date_souhaitee, heure_souhaitee, photos[], created_at, updated_at)
    PK: id_commande (UUID)
    FK: demandeur_id -> DEMANDEUR(id_demandeur)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire) [nullable]
    FK: categorie_id -> CATEGORIE_SERVICE(id_categorie) [nullable]
    FK: commune_id -> COMMUNE(id) [nullable]
    statut : ENUM ('demandee','acceptee','en_cours','terminee','annulee','refusee')

PROPOSITION (id_proposition, commande_id, prestataire_id, prix_propose_dzd,
             message, statut, created_at)
    PK: id_proposition (UUID)
    FK: commande_id -> COMMANDE(id_commande)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire)
    UK: (commande_id, prestataire_id)
    statut : ENUM ('en_attente','acceptee','refusee')

SUIVI_COMMANDE (id_suivi, commande_id, statut, commentaire, date_heure, par_utilisateur)
    PK: id_suivi (UUID)
    FK: commande_id -> COMMANDE(id_commande)
    FK: par_utilisateur -> UTILISATEUR(id_utilisateur)

FAVORIS (id_favoris, demandeur_id, prestataire_id, service_id, created_at)
    PK: id_favoris (UUID)
    FK: demandeur_id -> DEMANDEUR(id_demandeur)
    FK: prestataire_id -> PRESTATAIRE(id_prestataire) [nullable]
    FK: service_id -> SERVICE_OFFRE(id_offre) [nullable]
    UK: (demandeur_id, prestataire_id, service_id)
```

---

## 2.4 Dictionnaire de Données

### Groupe 1 — Core

| Entité | Attribut | Type | Contrainte | Description |
|--------|----------|------|------------|-------------|
| **UTILISATEUR** | `id_utilisateur` | UUID | PK | Identifiant unique |
| | `email` | VARCHAR(255) | UK, NOT NULL | Adresse e-mail (login) |
| | `password` | VARCHAR(128) | NOT NULL | Mot de passe haché |
| | `role` | ENUM | NOT NULL, DEFAULT 'customer' | admin / contractor / customer |
| | `nom` | VARCHAR(100) | NOT NULL | Nom de famille |
| | `prenom` | VARCHAR(100) | NOT NULL | Prénom |
| | `est_actif` | BOOLEAN | DEFAULT TRUE | Compte actif |
| **WILAYA** | `code` | VARCHAR(10) | UK, NOT NULL | Code officiel (ex. : 14) |
| | `nom_fr` | VARCHAR(100) | NOT NULL | Nom de la wilaya |

### Groupe 2 — Prestataire

| Entité | Attribut | Type | Contrainte | Description |
|--------|----------|------|------------|-------------|
| **CATEGORIE_SERVICE** | `nom_fr` | VARCHAR(100) | NOT NULL | Nom en français |
| | `nom_ar` | VARCHAR(100) | NOT NULL | Nom en arabe |
| | `nom_en` | VARCHAR(100) | NOT NULL | Nom en anglais |
| | `icone` | VARCHAR(50) | DEFAULT 'wrench' | Icône UI |
| **PRESTATAIRE** | `nom_entreprise` | VARCHAR(200) | nullable | Raison sociale |
| | `experience_annees` | INT | DEFAULT 0 | Années d'expérience |
| | `est_verifie` | BOOLEAN | DEFAULT FALSE | Validé par l'admin |
| | `certifications` | TEXT[] | DEFAULT '{}' | Liste des certifications |
| | `communes_couvertes` | INT[] | DEFAULT '{}' | IDs des communes couvertes |
| **SERVICE_OFFRE** | `titre` | VARCHAR(200) | NOT NULL | Intitulé du service |
| | `prix_dzd` | INT | NOT NULL | Prix en dinars algériens |
| | `duree_estimee_minutes` | INT | nullable | Durée estimée |
| | `est_disponible` | BOOLEAN | DEFAULT TRUE | Service disponible |
| **DISPONIBILITE** | `jour_semaine` | INT | CHECK(0-6) | 0=Lundi, 6=Dimanche |
| | `heure_debut` | TIME | NOT NULL | Début du créneau |
| | `heure_fin` | TIME | NOT NULL | Fin du créneau |
| **DOCUMENT_PRESTATAIRE** | `type_document` | VARCHAR(50) | NOT NULL | carte_identite/diplome/certificat |
| | `fichier_url` | VARCHAR(500) | NOT NULL | URL du fichier |
| | `est_verifie` | BOOLEAN | DEFAULT FALSE | Document vérifié par l'admin |

### Groupe 3 — Commandes

| Entité | Attribut | Type | Contrainte | Description |
|--------|----------|------|------------|-------------|
| **DEMANDEUR** | `communes_favoris` | INT[] | DEFAULT '{}' | Communes favorites |
| **COMMANDE** | `titre` | VARCHAR(200) | NOT NULL | Titre de la demande |
| | `statut` | VARCHAR(50) | DEFAULT 'demandee' | Cycle de vie |
| | `budget_dzd` | INT | nullable | Budget estimé |
| | `date_souhaitee` | DATE | nullable | Date souhaitée |
| | `photos` | TEXT[] | DEFAULT '{}' | Photos jointes |
| **PROPOSITION** | `prix_propose_dzd` | INT | NOT NULL | Prix proposé |
| | `message` | TEXT | nullable | Message du prestataire |
| | `statut` | VARCHAR(50) | DEFAULT 'en_attente' | en_attente/acceptee/refusee |
| **SUIVI_COMMANDE** | `statut` | VARCHAR(50) | NOT NULL | Statut enregistré |
| | `commentaire` | TEXT | nullable | Note explicative |
| **FAVORIS** | `prestataire_id` | UUID | nullable, FK | Prestataire favori |
| | `service_id` | UUID | nullable, FK | Service favori |

---

## 2.5 Machine à États : Cycle de Vie de la Commande

Le cycle de vie d'une commande suit une machine à états finie (*Finite State Machine*) :

```mermaid
stateDiagram-v2
    [*] --> demandee : Creation par le demandeur
    demandee --> acceptee : Proposition acceptee
    demandee --> annulee : Annulation par le demandeur
    demandee --> refusee : Refus global
    acceptee --> en_cours : Debut du travail (prestataire)
    acceptee --> annulee : Annulation
    en_cours --> terminee : Travail complete
    en_cours --> annulee : Annulation
    terminee --> [*]
    annulee --> [*]
    refusee --> [*]
```

| Transition | Acteur | Condition |
|-----------|--------|-----------|
| `demandee` → `acceptee` | Demandeur | Accepte une proposition parmi celles reçues |
| `acceptee` → `en_cours` | Prestataire | Démarre la prestation |
| `en_cours` → `terminee` | Prestataire | Travail achevé |
| `*` → `annulee` | Demandeur ou Prestataire | À tout moment avant `terminee` |

---

## 2.6 Conclusion du Chapitre

Ce chapitre a présenté l'analyse et la conception détaillées du système, couvrant les **trois premiers groupes** (Core, Prestataire, Commandes). L'approche hybride **UML + MERISE** a permis de couvrir :

- La **dimension dynamique** (traitements) via le diagramme de cas d'utilisation, le diagramme de séquence d'inscription prestataire et le diagramme de séquence du cycle de vie complet d'une commande.
- La **dimension statique** (données) via le MCD (16 entités), le MLD (16 relations) et le dictionnaire de données.
- La **dimension comportementale** via la machine à états de la commande (6 états, transitions conditionnelles).

Le modèle de **gestion des rôles par ENUM** offre un cadre de sécurité simple et adapté au périmètre du projet, complété par une couche de permissions applicatives dans le code Django. Le chapitre suivant présentera la **réalisation technique** du système.

---

> **Références :**
> - Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide*. Addison-Wesley.
> - Tardieu, H., Rochfeld, A., & Colletti, R. (1983). *La Méthode MERISE*. Éditions d'Organisation.
> - Harel, D. (1987). *Statecharts: A Visual Formalism for Complex Systems*. Science of Computer Programming.
