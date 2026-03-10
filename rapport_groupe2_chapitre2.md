# Chapitre II : Analyse et Conception du Module Prestataire

## Groupe 2 — Module Prestataire (Service Provider)

---

## 2.1 Introduction

Ce chapitre présente la phase d'analyse et de conception du module Prestataire. Nous y formalisons les besoins fonctionnels via des diagrammes UML (cas d'utilisation, séquence), puis modélisons la structure des données selon la méthode MERISE (MCD, MLD). L'objectif est de produire des modèles abstraits servant de **contrat de développement** pour l'implémentation technique.

---

## 2.2 Analyse des Besoins Fonctionnels

### 2.2.1 Acteurs du Module

| Acteur | Description | Actions principales |
|--------|-------------|---------------------|
| **Prestataire** | Utilisateur avec rôle `contractor` | Créer profil, gérer services, définir disponibilités, soumettre documents |
| **Administrateur** | Utilisateur avec rôle `admin` | Lister prestataires, vérifier/valider profils |
| **Visiteur** | Utilisateur non authentifié | Consulter les catégories de services |

### 2.2.2 Diagramme de Cas d'Utilisation

```mermaid
graph LR
    subgraph Acteurs
        P["Prestataire"]
        A["Administrateur"]
        V["Visiteur"]
    end

    subgraph "Module Prestataire G2"
        UC1["Creer profil prestataire"]
        UC2["Consulter son profil"]
        UC3["Modifier son profil"]
        UC4["Ajouter un service"]
        UC5["Lister ses services"]
        UC6["Modifier/Supprimer un service"]
        UC7["Definir ses disponibilites"]
        UC8["Soumettre des documents"]
        UC9["Consulter statut verification"]
        UC10["Consulter les categories"]
        UC11["Lister tous les prestataires"]
        UC12["Verifier un prestataire"]
    end

    P --> UC1
    P --> UC2
    P --> UC3
    P --> UC4
    P --> UC5
    P --> UC6
    P --> UC7
    P --> UC8
    P --> UC9

    V --> UC10
    P --> UC10

    A --> UC11
    A --> UC12
```

### 2.2.3 Besoins Fonctionnels Détaillés

| ID | Besoin | Priorité | Description |
|----|--------|----------|-------------|
| BF-01 | Inscription prestataire | Haute | Un utilisateur `contractor` peut créer son profil professionnel |
| BF-02 | Gestion des services | Haute | CRUD complet des services avec prix, durée, catégorie |
| BF-03 | Disponibilités | Moyenne | Créneaux hebdomadaires (jour, heure début/fin) |
| BF-04 | Documents | Haute | Upload de justificatifs (identité, diplômes, certificats) |
| BF-05 | Vérification admin | Haute | Workflow de validation des prestataires et documents |
| BF-06 | Catégories trilingues | Moyenne | Catalogue de catégories en FR/AR/EN |
| BF-07 | Zones couvertes | Moyenne | Communes (IDs) desservies par le prestataire |

---

## 2.3 Diagrammes de Séquence

### 2.3.1 Inscription et Publication d'un Service

```mermaid
sequenceDiagram
    actor P as Prestataire
    participant WEB as Interface Web
    participant API as API DRF
    participant DB as PostgreSQL

    P->>WEB: S inscrit (role=contractor)
    WEB->>API: POST /api/auth/register/
    API->>DB: INSERT utilisateur
    DB-->>API: Confirme (UUID)
    API-->>WEB: 201 + JWT tokens
    WEB-->>P: Inscription reussie

    P->>WEB: Cree profil professionnel
    WEB->>API: POST /api/prestataire/register/
    Note over API: Verifie role==contractor<br/>Verifie unicite
    API->>DB: INSERT prestataire
    DB-->>API: Profil cree
    API-->>WEB: 201 + profil complet
    WEB-->>P: Profil cree

    P->>WEB: Ajoute un service
    WEB->>API: POST /api/prestataire/services/
    Note over API: Permission IsContractor
    API->>DB: INSERT service_offre
    DB-->>API: Service cree
    API-->>WEB: 201 + details service
    WEB-->>P: Service publie
```

### 2.3.2 Workflow de Vérification Admin

```mermaid
sequenceDiagram
    actor P as Prestataire
    participant API as API DRF
    participant DB as PostgreSQL
    actor A as Administrateur

    P->>API: POST /api/prestataire/documents/
    Note over API: type=carte_identite
    API->>DB: INSERT document_prestataire
    DB-->>API: OK
    API-->>P: 201 Document soumis

    P->>API: GET /api/prestataire/verif-status/
    API->>DB: SELECT documents + est_verifie
    DB-->>API: {est_verifie: false, docs_soumis: 1, docs_verifies: 0}
    API-->>P: Statut verification

    A->>API: GET /api/admin/prestataires/
    API->>DB: SELECT all prestataires
    DB-->>API: Liste
    API-->>A: Prestataires non verifies

    A->>API: PUT /api/admin/prestataires/{id}/verify/
    Note over API: Permission IsAdminRole
    API->>DB: UPDATE prestataire SET est_verifie=true
    DB-->>API: OK
    API-->>A: Profil verifie

    P->>API: GET /api/prestataire/verif-status/
    API->>DB: SELECT
    DB-->>API: {est_verifie: true}
    API-->>P: Prestataire verifie ✓
```

---

## 2.4 Modélisation des Données (MERISE)

### 2.4.1 Modèle Conceptuel de Données (MCD)

Le MCD ci-dessous couvre les **5 entités** du module Prestataire et leurs relations avec le module Auth (G1) :

```mermaid
erDiagram
    UTILISATEUR {
        uuid id PK
        varchar email UK
        enum role
        varchar nom
        varchar prenom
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

    UTILISATEUR ||--o| PRESTATAIRE : "est prestataire"
    PRESTATAIRE ||--o{ SERVICE_OFFRE : "propose"
    CATEGORIE_SERVICE ||--o{ SERVICE_OFFRE : "categorise"
    PRESTATAIRE ||--o{ DISPONIBILITE : "a des creneaux"
    PRESTATAIRE ||--o{ DOCUMENT_PRESTATAIRE : "soumet"
```

**Cardinalités :**
- Un `UTILISATEUR` peut avoir **0 ou 1** profil `PRESTATAIRE` (OneToOne).
- Un `PRESTATAIRE` peut proposer **0 à N** services (`SERVICE_OFFRE`).
- Chaque `SERVICE_OFFRE` appartient à **exactement 1** `CATEGORIE_SERVICE`.
- Un `PRESTATAIRE` peut avoir **0 à N** créneaux de `DISPONIBILITE`.
- Un `PRESTATAIRE` peut soumettre **0 à N** `DOCUMENT_PRESTATAIRE`.

### 2.4.2 Modèle Logique de Données (MLD)

```
CATEGORIE_SERVICE (id_categorie, nom_fr, nom_ar, nom_en, icone, est_actif)
    PK: id_categorie (UUID)

PRESTATAIRE (id_prestataire, id_utilisateur, nom_entreprise, description,
             experience_annees, est_verifie, taux_reponse_minutes,
             certifications[], communes_couvertes[], created_at, updated_at)
    PK: id_prestataire (UUID)
    FK: id_utilisateur → UTILISATEUR(id_utilisateur) [UNIQUE, ON DELETE CASCADE]

SERVICE_OFFRE (id_offre, id_prestataire, id_categorie, titre, description,
               prix_dzd, duree_estimee_minutes, est_disponible, created_at)
    PK: id_offre (UUID)
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [ON DELETE CASCADE]
    FK: id_categorie → CATEGORIE_SERVICE(id_categorie)

DISPONIBILITE (id_dispo, id_prestataire, jour_semaine, heure_debut, heure_fin, est_disponible)
    PK: id_dispo (UUID)
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [ON DELETE CASCADE]
    CHECK: jour_semaine BETWEEN 0 AND 6

DOCUMENT_PRESTATAIRE (id_document, id_prestataire, type_document, fichier_url,
                       est_verifie, date_upload)
    PK: id_document (UUID)
    FK: id_prestataire → PRESTATAIRE(id_prestataire) [ON DELETE CASCADE]
```

### 2.4.3 Dictionnaire de Données

| Entité | Attribut | Type | Contrainte | Description |
|--------|----------|------|------------|-------------|
| **CATEGORIE_SERVICE** | `id_categorie` | UUID | PK | Identifiant unique |
| | `nom_fr` | VARCHAR(100) | NOT NULL | Nom en français |
| | `nom_ar` | VARCHAR(100) | NOT NULL | Nom en arabe |
| | `nom_en` | VARCHAR(100) | NOT NULL | Nom en anglais |
| | `icone` | VARCHAR(50) | DEFAULT 'wrench' | Icône UI (Lucide icon name) |
| | `est_actif` | BOOLEAN | DEFAULT TRUE | Catégorie active/visible |
| **PRESTATAIRE** | `id_prestataire` | UUID | PK | Identifiant unique |
| | `id_utilisateur` | UUID | FK, UNIQUE | Lien vers utilisateur (1-to-1) |
| | `nom_entreprise` | VARCHAR(200) | nullable | Raison sociale / nom commercial |
| | `description` | TEXT | nullable | Présentation professionnelle |
| | `experience_annees` | INTEGER | DEFAULT 0 | Années d'expérience |
| | `est_verifie` | BOOLEAN | DEFAULT FALSE | Validé par administrateur |
| | `taux_reponse_minutes` | INTEGER | nullable | Temps moyen de réponse |
| | `certifications` | TEXT[] | DEFAULT '{}' | Liste des certifications |
| | `communes_couvertes` | INTEGER[] | DEFAULT '{}' | IDs des communes desservies |
| **SERVICE_OFFRE** | `id_offre` | UUID | PK | Identifiant unique |
| | `titre` | VARCHAR(200) | NOT NULL | Intitulé du service |
| | `prix_dzd` | INTEGER | NOT NULL | Prix en dinars algériens |
| | `duree_estimee_minutes` | INTEGER | nullable | Durée estimée de la prestation |
| | `est_disponible` | BOOLEAN | DEFAULT TRUE | Service actuellement proposé |
| **DISPONIBILITE** | `jour_semaine` | INTEGER | CHECK(0-6) | 0=Lundi … 6=Dimanche |
| | `heure_debut` | TIME | NOT NULL | Début du créneau de disponibilité |
| | `heure_fin` | TIME | NOT NULL | Fin du créneau |
| **DOCUMENT** | `type_document` | VARCHAR(50) | NOT NULL | carte_identite / diplome / certificat |
| | `fichier_url` | VARCHAR(500) | NOT NULL | URL du fichier uploadé |
| | `est_verifie` | BOOLEAN | DEFAULT FALSE | Vérifié par l'administrateur |

---

## 2.5 Conclusion du Chapitre

Ce chapitre a formalisé les besoins du module Prestataire via l'analyse UML (cas d'utilisation, séquences d'inscription et de vérification) et la modélisation MERISE (MCD à 6 entités, MLD, dictionnaire de données). Le module s'articule autour de **5 tables propres** reliées au modèle `Utilisateur` du Groupe 1 par des clés étrangères. L'utilisation de `ArrayField` PostgreSQL pour les certifications et zones couvertes simplifie le schéma tout en offrant des capacités de filtrage avancées.

Le chapitre suivant présentera la **réalisation technique** : implémentation des modèles Django, sérialiseurs DRF, endpoints API et interface d'administration.

---

> **Références :**
> - Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide*. Addison-Wesley.
> - Tardieu, H., Rochfeld, A., & Colletti, R. (1983). *La Méthode MERISE*. Éditions d'Organisation.
