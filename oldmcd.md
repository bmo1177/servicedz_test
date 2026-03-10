### pour cette semaine

1 les interface de log in et register et mot de passe oublié

2 les table de base de donneé que en utulise

3 le langage que en a utilisé

4 les champ que on a utulise

le debaut de la programmation

core/

 ├── core/

 │    ├── settings.py

 │    ├── urls.py

 │

 ├── accounts/

 │    ├── models.py

 │    ├── serializers.py

 │    ├── views.py

 │    ├── permissions.py

 │    ├── urls.py

┌─────────────────────────────────────────────────────────────────────────────────┐

│                    MCD - AUTHENTIFICATION \& ADMINISTRATION                      │

│                              (Notation Merise)                                  │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                                    ENTITÉS                                      │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│         ROLE                │       │      PERMISSION             │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_role: INT              │       │ # id\_permission: INT        │

│   nom\_role: VARCHAR(50)     │       │   code\_permission: VARCHAR  │

│   description: TEXT         │       │   nom\_permission: VARCHAR   │

│   niveau\_hierarchique: INT  │       │   module: VARCHAR(50)       │

│   est\_actif: BOOLEAN        │       │   description: TEXT         │

│   permissions\_json: JSON    │       │   est\_actif: BOOLEAN        │

│   date\_creation: TIMESTAMP  │       │   date\_creation: TIMESTAMP  │

└─────────────────────────────┘       └─────────────────────────────┘

              │                                    │

              │ 1,N                                │ 1,N

              └────────────┬───────────────────────┘

                           │ 0,N

              ┌────────────▼───────────────────────┐

              │      ROLE\_PERMISSION (ASSOCIATION) │

              ├────────────────────────────────────┤

              │ # id\_role: INT <<FK>>              │

              │ # id\_permission: INT <<FK>>        │

              │   date\_attribution: TIMESTAMP      │

              │   attribue\_par: UUID <<FK>>        │

              └────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                                    UTILISATEUR                                  │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐

│      UTILISATEUR            │

├─────────────────────────────┤

│ # id\_utilisateur: UUID      │

│   email: VARCHAR(255)       │

│   mot\_de\_passe\_hash: VARCHAR│

│   nom: VARCHAR(100)         │

│   prenom: VARCHAR(100)      │

│   telephone: VARCHAR(20)    │

│   avatar\_url: VARCHAR(500)  │

│   est\_email\_verifie: BOOLEAN│

│   est\_actif: BOOLEAN        │

│   est\_staff: BOOLEAN        │

│   est\_superuser: BOOLEAN    │

│   date\_inscription: TIMESTAMP│

│   derniere\_connexion: TIMESTAMP│

│   derniere\_ip: INET         │

│   tentatives\_echouees: INT  │

│   verrouille\_jusqu\_a: TIMESTAMP│

│   doit\_changer\_mdp: BOOLEAN │

│   date\_dernier\_changement\_mdp: TIMESTAMP│

│   langue\_preference: VARCHAR(10)│

│   fuseau\_horaire: VARCHAR(50)│

│ > id\_role: INT <<FK>>       │

└─────────────────────────────┘

              │

              │ 1,1

              ▼

┌─────────────────────────────┐

│         ROLE                │

└─────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                              SESSIONS \& TOKENS                                  │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│      SESSION\_ACTIVE         │       │    REFRESH\_TOKEN            │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_session: UUID          │       │ # id\_token: UUID            │

│ > id\_utilisateur: UUID <<FK│       │ > id\_utilisateur: UUID <<FK>│

│   jeton\_session: VARCHAR(255)│      │   token\_hash: VARCHAR(255)  │

│   ip\_adresse: INET          │       │   jti: VARCHAR(255)         │

│   user\_agent: TEXT          │       │   emis\_le: TIMESTAMP        │

│   appareil\_nom: VARCHAR(100)│       │   expire\_le: TIMESTAMP      │

│   appareil\_type: VARCHAR(50)│       │   est\_revoke: BOOLEAN       │

│   localisation: VARCHAR(255)│       │   appareil\_info: TEXT       │

│   est\_actif: BOOLEAN        │       │   ip\_creation: INET         │

│   cree\_le: TIMESTAMP        │       │   date\_revocation: TIMESTAMP│

│   expire\_le: TIMESTAMP      │       │   remplace\_par: UUID <<FK>> │

│   derniere\_activite: TIMESTAMP      │   est\_rotation: BOOLEAN     │

│   est\_revoquee: BOOLEAN     │       └─────────────────────────────┘

│   motif\_revocation: VARCHAR │                 │

│   est\_mobile: BOOLEAN       │                 │ 0,1 (auto-référence)

│   est\_web: BOOLEAN          │                 ▼

└─────────────────────────────┘       ┌─────────────────────────────┐

                                      │    REFRESH\_TOKEN (historique)│

                                      │    (auto-référence rotation) │

                                      └─────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                              HISTORIQUE \& AUDIT                                 │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│    HISTORIQUE\_CONNEXION     │       │    JOURNAL\_ACTIVITE         │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_historique: UUID       │       │ # id\_journal: UUID          │

│ > id\_utilisateur: UUID <<FK│       │ > id\_utilisateur: UUID <<FK>│

│   email\_tente: VARCHAR(255) │       │   type\_action: VARCHAR(50)  │

│   ip\_adresse: INET          │       │   categorie: VARCHAR(50)    │

│   user\_agent: TEXT          │       │   description: TEXT         │

│   succes: BOOLEAN           │       │   entite\_concernee: VARCHAR │

│   motif\_echec: VARCHAR(50)  │       │   id\_entite: UUID           │

│   type\_auth: VARCHAR(20)    │       │   donnees\_avant: JSON       │

│   timestamp: TIMESTAMP      │       │   donnees\_apres: JSON       │

│   localisation: VARCHAR(255)│       │   ip\_adresse: INET          │

│   est\_suspect: BOOLEAN      │       │   user\_agent: TEXT          │

│   score\_risque: INT         │       │   timestamp: TIMESTAMP      │

│   session\_id: UUID <<FK>>   │       │   session\_id: UUID <<FK>>   │

└─────────────────────────────┘       │   est\_succes: BOOLEAN       │

                                      │   message\_erreur: TEXT      │

                                      └─────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                         VÉRIFICATION \& RÉCUPÉRATION                             │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│ TOKEN\_VERIFICATION\_EMAIL    │       │  TOKEN\_REINITIALISATION\_MDP │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_token: UUID            │       │ # id\_token: UUID            │

│ > id\_utilisateur: UUID <<FK│       │ > id\_utilisateur: UUID <<FK>│

│   token: UUID               │       │   token: UUID               │

│   cree\_le: TIMESTAMP        │       │   cree\_le: TIMESTAMP        │

│   expire\_le: TIMESTAMP      │       │   expire\_le: TIMESTAMP      │

│   est\_utilise: BOOLEAN      │       │   est\_utilise: BOOLEAN      │

│   utilise\_le: TIMESTAMP     │       │   utilise\_le: TIMESTAMP     │

│   ip\_creation: INET         │       │   ip\_creation: INET         │

│   navigateur: VARCHAR(255)  │       │   navigateur: VARCHAR(255)  │

└─────────────────────────────┘       └─────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                         CLÉS API (Services Externes)                            │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐

│         CLE\_API             │

├─────────────────────────────┤

│ # id\_cle: UUID              │

│ > id\_utilisateur: UUID <<FK│

│   nom\_cle: VARCHAR(100)     │

│   cle\_hash: VARCHAR(255)    │

│   permissions: JSON         │

│   derniere\_utilisation: TIMESTAMP│

│   nombre\_appels: INT        │

│   quota\_journalier: INT     │

│   est\_active: BOOLEAN       │

│   cree\_le: TIMESTAMP        │

│   expire\_le: TIMESTAMP      │

│   revoque\_le: TIMESTAMP     │

│   motif\_revocation: TEXT    │

└─────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│                    ═══════════════════════════════════                          │

│                              PARTIE ADMINISTRATION                              │

│                    ═══════════════════════════════════                          │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│      ADMIN\_ACTION           │       │    MODERATION\_AVIS          │

│    (Log admin)              │       │    (Gestion contenu)        │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_action: UUID           │       │ # id\_moderation: UUID       │

│ > id\_admin: UUID <<FK>>     │       │ > id\_moderateur: UUID <<FK>│

│   type\_action: VARCHAR(50)  │       │   type\_contenu: VARCHAR(20) │

│   cible\_type: VARCHAR(50)   │       │   id\_contenu: UUID          │

│   cible\_id: UUID            │       │   auteur\_contenu: UUID <<FK>│

│   description: TEXT         │       │   motif\_signalement: TEXT   │

│   anciennes\_valeurs: JSON   │       │   decision: VARCHAR(20)     │

│   nouvelles\_valeurs: JSON   │       │   justification: TEXT       │

│   justification: TEXT       │       │   action\_prise: VARCHAR(50) │

│   est\_reversible: BOOLEAN   │       │   est\_approuve: BOOLEAN     │

│   action\_inverse: JSON      │       │   modere\_le: TIMESTAMP      │

│   timestamp: TIMESTAMP      │       │   est\_auto: BOOLEAN         │

│   ip\_admin: INET            │       │   score\_toxicite: FLOAT     │

└─────────────────────────────┘       └─────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│   PARAMETRE\_PLATEFORME      │       │    BANNISSEMENT             │

│   (Configuration)           │       │    (Sanctions)              │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_param: INT             │       │ # id\_bannissement: UUID     │

│   cle: VARCHAR(100)         │       │ > id\_utilisateur: UUID <<FK>│

│   valeur: TEXT              │       │   type\_bannissement: VARCHAR│

│   categorie: VARCHAR(50)    │       │   raison: TEXT              │

│   description: TEXT         │       │   preuve: JSON              │

│   modifiable\_par: VARCHAR   │       │   decide\_par: UUID <<FK>>   │

│   date\_modification: TIMESTAMP      │   date\_debut: TIMESTAMP     │

│   modifie\_par: UUID <<FK>>  │       │   date\_fin: TIMESTAMP       │

└─────────────────────────────┘       │   est\_permanent: BOOLEAN    │

                                      │   est\_leve: BOOLEAN         │

                                      │   leve\_par: UUID <<FK>>     │

                                      │   leve\_le: TIMESTAMP        │

                                      │   appel\_possible: BOOLEAN   │

                                      └─────────────────────────────┘



┌─────────────────────────────┐       ┌─────────────────────────────┐

│   STATISTIQUE\_ADMIN         │       │    ALERTE\_SECURITE          │

│   (Cache stats)             │       │    (Notifications admin)    │

├─────────────────────────────┤       ├─────────────────────────────┤

│ # id\_stat: UUID             │       │ # id\_alerte: UUID           │

│   type\_stat: VARCHAR(50)    │       │   niveau: VARCHAR(20)       │

│   periode: VARCHAR(20)      │       │   categorie: VARCHAR(50)    │

│   date\_debut: DATE          │       │   titre: VARCHAR(255)       │

│   date\_fin: DATE            │       │   description: TEXT         │

│   donnees: JSON             │       │   donnees\_contexte: JSON    │

│   calcule\_le: TIMESTAMP     │       │   est\_lue: BOOLEAN          │

│   est\_publie: BOOLEAN       │       │   traite\_par: UUID <<FK>>   │

└─────────────────────────────┘       │   traite\_le: TIMESTAMP      │

                                      │   action\_prise: TEXT        │

                                      │   cree\_le: TIMESTAMP        │

                                      └─────────────────────────────┘



═══════════════════════════════════════════════════════════════════════════════════

                              ASSOCIATIONS DÉTAILLÉES

═══════════════════════════════════════════════════════════════════════════════════



┌─────────────────────────────────────────────────────────────────────────────────┐

│ UTILISATEUR ───────┬────────────────────────────────────────────────────────────┤

│                    │                                                                    │

│  • appartient à    │ 1,1 ───────────────> ROLE                                        │

│                    │                                                                    │

│  • possède         │ 0,N ───────────────> SESSION\_ACTIVE                              │

│    (sessions actives)                                                                    │

│                    │                                                                    │

│  • détient         │ 0,N ───────────────> REFRESH\_TOKEN                               │

│    (tokens JWT)    │                                                                    │

│                    │                                                                    │

│  • génère          │ 0,N ───────────────> HISTORIQUE\_CONNEXION                        │

│    (historique)    │                                                                    │

│                    │                                                                    │

│  • produit         │ 0,N ───────────────> JOURNAL\_ACTIVITE                            │

│    (audit trail)   │                                                                    │

│                    │                                                                    │

│  • reçoit          │ 0,N ───────────────> TOKEN\_VERIFICATION\_EMAIL                    │

│    (emails)        │                                                                    │

│                    │                                                                    │

│  • demande         │ 0,N ───────────────> TOKEN\_REINITIALISATION\_MDP                  │

│    (reset mdp)     │                                                                    │

│                    │                                                                    │

│  • utilise         │ 0,N ───────────────> CLE\_API                                     │

│    (API keys)      │                                                                    │

│                    │                                                                    │

│  • subit           │ 0,N ───────────────> BANNISSEMENT                                │

│    (sanctions)     │                                                                    │

│                    │                                                                    │

│  • effectue        │ 0,N ───────────────> ADMIN\_ACTION                                │

│    (actions admin) │ \[spécialisation: est\_staff = true]                               │

│                    │                                                                    │

│  • modère          │ 0,N ───────────────> MODERATION\_AVIS                             │

│    (contenu)       │ \[spécialisation: est\_staff = true]                               │

│                    │                                                                    │

│  • traite          │ 0,N ───────────────> ALERTE\_SECURITE                             │

│    (alertes)       │ \[spécialisation: est\_staff = true]                               │

│                    │                                                                    │

│  • modifie         │ 0,N ───────────────> PARAMETRE\_PLATEFORME                        │

│    (config)        │ \[spécialisation: est\_superuser = true]                           │

│                    │                                                                    │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│ SESSION\_ACTIVE ────┬────────────────────────────────────────────────────────────┤

│                    │                                                                    │

│  • appartient à    │ 1,1 ───────────────> UTILISATEUR                               │

│                    │                                                                    │

│  • génère          │ 0,N ───────────────> HISTORIQUE\_CONNEXION                        │

│    (lien historique)                                                                     │

│                    │                                                                    │

│  • produit         │ 0,N ───────────────> JOURNAL\_ACTIVITE                            │

│    (activités)     │                                                                    │

│                    │                                                                    │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│ REFRESH\_TOKEN ─────┬────────────────────────────────────────────────────────────┤

│                    │                                                                    │

│  • appartient à    │ 1,1 ───────────────> UTILISATEUR                               │

│                    │                                                                    │

│  • remplace        │ 0,1 ───────────────> REFRESH\_TOKEN (auto-référence)            │

│    (rotation)      │ \[quand rotation de token]                                      │

│                    │                                                                    │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│ ROLE ──────────────┬────────────────────────────────────────────────────────────┤

│                    │                                                                    │

│  • contient        │ 1,N ───────────────> UTILISATEUR                               │

│    (utilisateurs)  │                                                                    │

│                    │                                                                    │

│  • possède         │ 1,N ───────────────> ROLE\_PERMISSION                           │

│    (permissions)   │                                                                    │

│                    │                                                                    │

└─────────────────────────────────────────────────────────────────────────────────┘



┌─────────────────────────────────────────────────────────────────────────────────┐

│ PERMISSION ────────┬────────────────────────────────────────────────────────────┤

│                    │                                                                    │

│  • attribuée à     │ 1,N ───────────────> ROLE\_PERMISSION                           │

│    (via rôles)     │                                                                    │

│                    │                                                                    │

└─────────────────────────────────────────────────────────────────────────────────┘



═══════════════════════════════════════════════════════════════════════════════════

                              CONTRAINTES \& RÈGLES

═══════════════════════════════════════════════════════════════════════════════════



┌─────────────────────────────────────────────────────────────────────────────────┐

│ RÈGLES MÉTIER                                                                   │

├─────────────────────────────────────────────────────────────────────────────────┤

│                                                                                 │

│  R1. Un UTILISATEUR a obligatoirement un et un seul ROLE (1,1)                 │

│                                                                                 │

│  R2. Un UTILISATEUR peut avoir 0 ou plusieurs SESSION\_ACTIVE simultanément     │

│      (multi-appareils autorisés)                                               │

│                                                                                 │

│  R3. Une SESSION\_ACTIVE expire après 30 minutes d'inactivité (configurable)    │

│                                                                                 │

│  R4. Un REFRESH\_TOKEN expire après 7 jours et peut être révoqué                │

│                                                                                 │

│  R5. Un UTILISATEUR verrouillé (tentatives échouées >= 5) ne peut pas se       │

│      connecter avant 'verrouille\_jusqu\_a'                                       │

│                                                                                 │

│  R6. Un TOKEN\_VERIFICATION\_EMAIL expire après 24 heures                        │

│                                                                                 │

│  R7. Un TOKEN\_REINITIALISATION\_MDP expire après 1 heure                        │

│                                                                                 │

│  R8. Seul un UTILISATEUR avec est\_staff = true peut créer des ADMIN\_ACTION     │

│                                                                                 │

│  R9. Seul un UTILISATEUR avec est\_superuser = true peut modifier les           │

│      PARAMETRE\_PLATEFORME critiques (sécurité, email SMTP, etc.)               │

│                                                                                 │

│  R10. Un BANNISSEMENT permanent (est\_permanent = true) n'a pas de date\_fin     │

│                                                                                 │

│  R11. La suppression d'un UTILISATEUR (soft delete) conserve l'historique      │

│      via anonymisation (email -> hash, nom -> "Utilisateur supprimé")          │

│                                                                                 │

│  R12. Une CLE\_API inactive ou expirée ne peut pas authentifier de requêtes     │

│                                                                                 │

│  R13. Le JOURNAL\_ACTIVITE est immuable (aucune modification possible après     │

│      création) pour garantir l'intégrité de l'audit                            │

│                                                                                 │

└─────────────────────────────────────────────────────────────────────────────────┘



═══════════════════════════════════════════════════════════════════════════════════

                              HÉRITAGE / SPÉCIALISATION

═══════════════════════════════════════════════════════════════════════════════════



┌─────────────────────────────────────────────────────────────────────────────────┐

│                                                                                 │

│                         ┌─────────────────┐                                     │

│                         │   UTILISATEUR   │                                     │

│                         │   (classe mère) │                                     │

│                         └────────┬────────┘                                     │

│                                  │                                              │

│              ┌───────────────────┼───────────────────┐                          │

│              │                   │                   │                          │

│              ▼                   ▼                   ▼                          │

│    ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐                 │

│    │  ADMINISTRATEUR │ │  PRESTATAIRE    │ │   DEMANDEUR     │                 │

│    │  (est\_staff=true)│ │  (role\_id=2)    │ │   (role\_id=3)   │                 │

│    └─────────────────┘ └─────────────────┘ └─────────────────┘                 │

│                                                                                 │

│  → Spécialisation par rôle (discriminant: id\_role)                             │

│  → Tables filles dans les modules respectifs (Groupe 2 et 3)                   │

│                                                                                 │

└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────┐

│                           VUE D'ENSEMBLE DE VOTRE PARTIE                        │

├─────────────────────────────────────────────────────────────────────────────────┤

│                                                                                 │

│   ┌──────────────┐         ┌──────────────┐         ┌──────────────┐           │

│   │    ROLE      │◄───────►│  UTILISATEUR │◄───────►│   SESSION    │           │

│   │   (3 rôles)  │   1,N   │   (central)  │   1,N   │   (active)   │           │

│   └──────────────┘         └──────┬───────┘         └──────────────┘           │

│          ▲                        │                                               │

│          │                        │         ┌──────────────┐                     │

│          │                        ├────────►│ REFRESH\_TOKEN│                     │

│   ┌──────┴──────┐                 │         │   (JWT)      │                     │

│   │ PERMISSION  │                 │         └──────────────┘                     │

│   │  (droits)   │                 │                                               │

│   └─────────────┘                 │         ┌──────────────┐                     │

│                                   ├────────►│   CLE\_API    │                     │

│                                   │         │(WhatsApp/IA) │                     │

│                                   │         └──────────────┘                     │

│                                   │                                               │

│                                   │         ┌──────────────┐                     │

│                                   ├────────►│   HISTORIQUE │                     │

│                                   │         │  CONNEXION   │                     │

│                                   │         └──────────────┘                     │

│                                   │                                              │

│                                   │         ┌──────────────┐                     │

│                                   └────────►│    JOURNAL   │                     │

│                                             │  ACTIVITÉ    │                     │

│                                             └──────────────┘                     │

│                                                                                  │

│   ═══════════════════════════════════════════════════════════════════════        │

│                           PARTIE ADMINISTRATION                                  │

│   ═══════════════════════════════════════════════════════════════════════        │

│                                                                                  │

│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │

│   │ ADMIN\_ACTION │  │ MODERATION   │  │ PARAMETRE    │  │ BANNISSEMENT │         │

│   │   (logs)     │  │   (avis)     │  │  (config)    │  │ (sanctions)  │         │

│   └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘         │

│                                                                                  │

│   ┌──────────────┐  ┌──────────────┐                                             │

│   │    ALERTE    │  │   STATISTIQUE│                                             │

│   │   SECURITE   │  │    ADMIN     │                                             │

│   └──────────────┘  └──────────────┘                                             │

│                                                                                  │

└────────────────────────────────────────────────────────────────────────────────┘

-- =====================================================

-- MCD AUTHENTIFICATION \& ADMINISTRATION - POSTGRESQL

-- =====================================================



-- Extension pour UUID

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";



-- =====================================================

-- 1. RÔLES ET PERMISSIONS

-- =====================================================



CREATE TABLE role (

    id\_role SERIAL PRIMARY KEY,

    nom\_role VARCHAR(50) UNIQUE NOT NULL,

    description TEXT,

    niveau\_hierarchique INT NOT NULL CHECK (niveau\_hierarchique BETWEEN 1 AND 3),

    est\_actif BOOLEAN DEFAULT true,

    permissions\_json JSONB DEFAULT '\[]',

    date\_creation TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE permission (

    id\_permission SERIAL PRIMARY KEY,

    code\_permission VARCHAR(100) UNIQUE NOT NULL,

    nom\_permission VARCHAR(100) NOT NULL,

    module VARCHAR(50) NOT NULL, -- 'utilisateurs', 'prestataires', 'avis', etc.

    description TEXT,

    est\_actif BOOLEAN DEFAULT true,

    date\_creation TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE role\_permission (

    id\_role INT REFERENCES role(id\_role) ON DELETE CASCADE,

    id\_permission INT REFERENCES permission(id\_permission) ON DELETE CASCADE,

    date\_attribution TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    attribue\_par UUID, -- Référence vers utilisateur admin

    PRIMARY KEY (id\_role, id\_permission)

);



-- =====================================================

-- 2. UTILISATEURS

-- =====================================================



CREATE TABLE utilisateur (

    id\_utilisateur UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    email VARCHAR(255) UNIQUE NOT NULL,

    mot\_de\_passe\_hash VARCHAR(255) NOT NULL,

    nom VARCHAR(100) NOT NULL,

    prenom VARCHAR(100) NOT NULL,

    telephone VARCHAR(20),

    avatar\_url VARCHAR(500),

 

    -- Flags sécurité

    est\_email\_verifie BOOLEAN DEFAULT false,

    est\_actif BOOLEAN DEFAULT true,

    est\_staff BOOLEAN DEFAULT false,        -- Accès admin

    est\_superuser BOOLEAN DEFAULT false,    -- Super-admin

 

    -- Métadonnées

    date\_inscription TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    derniere\_connexion TIMESTAMP,

    derniere\_ip INET,

 

    -- Protection brute force

    tentatives\_echouees INT DEFAULT 0,

    verrouille\_jusqu\_a TIMESTAMP,

 

    -- Politique MDP

    doit\_changer\_mdp BOOLEAN DEFAULT false,

    date\_dernier\_changement\_mdp TIMESTAMP,

 

    -- Préférences

    langue\_preference VARCHAR(10) DEFAULT 'fr',

    fuseau\_horaire VARCHAR(50) DEFAULT 'Europe/Paris',

 

    -- Clé étrangère

    id\_role INT NOT NULL REFERENCES role(id\_role),

 

    -- Index

    CONSTRAINT chk\_email\_format CHECK (email ~\* '^\[A-Za-z0-9.\_%+-]+@\[A-Za-z0-9.-]+\\.\[A-Za-z]{2,}$')

);



CREATE INDEX idx\_utilisateur\_email ON utilisateur(email);

CREATE INDEX idx\_utilisateur\_role ON utilisateur(id\_role, est\_actif);

CREATE INDEX idx\_utilisateur\_verrouille ON utilisateur(verrouille\_jusqu\_a) WHERE verrouille\_jusqu\_a IS NOT NULL;



-- =====================================================

-- 3. SESSIONS (Comme demandé)

-- =====================================================



CREATE TABLE session\_active (

    id\_session UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur) ON DELETE CASCADE,

    jeton\_session VARCHAR(255) UNIQUE NOT NULL,

    ip\_adresse INET NOT NULL,

    user\_agent TEXT NOT NULL,

    appareil\_nom VARCHAR(100),

    appareil\_type VARCHAR(50) CHECK (appareil\_type IN ('mobile', 'desktop', 'tablet', 'autre')),

    localisation VARCHAR(255),

    est\_actif BOOLEAN DEFAULT true,

    cree\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    expire\_le TIMESTAMP NOT NULL,

    derniere\_activite TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    est\_revoquee BOOLEAN DEFAULT false,

    motif\_revocation VARCHAR(100),

    est\_mobile BOOLEAN DEFAULT false,

    est\_web BOOLEAN DEFAULT true,

 

    CONSTRAINT chk\_expire\_apres\_cree CHECK (expire\_le > cree\_le)

);



CREATE INDEX idx\_session\_utilisateur ON session\_active(id\_utilisateur, est\_actif);

CREATE INDEX idx\_session\_expire ON session\_active(expire\_le) WHERE est\_actif = true;

CREATE INDEX idx\_session\_jeton ON session\_active(jeton\_session);



-- =====================================================

-- 4. TOKENS JWT (Refresh)

-- =====================================================



CREATE TABLE refresh\_token (

    id\_token UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur) ON DELETE CASCADE,

    token\_hash VARCHAR(255) UNIQUE NOT NULL,

    jti VARCHAR(255) UNIQUE NOT NULL, -- JWT ID unique

    emis\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    expire\_le TIMESTAMP NOT NULL,

    est\_revoke BOOLEAN DEFAULT false,

    appareil\_info TEXT,

    ip\_creation INET,

    date\_revocation TIMESTAMP,

    remplace\_par UUID REFERENCES refresh\_token(id\_token), -- Rotation

    est\_rotation BOOLEAN DEFAULT false,

 

    CONSTRAINT chk\_refresh\_expire CHECK (expire\_le > emis\_le)

);



CREATE INDEX idx\_refresh\_utilisateur ON refresh\_token(id\_utilisateur, est\_revoke);

CREATE INDEX idx\_refresh\_expire ON refresh\_token(expire\_le);



-- =====================================================

-- 5. HISTORIQUE \& AUDIT

-- =====================================================



CREATE TABLE historique\_connexion (

    id\_historique UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID REFERENCES utilisateur(id\_utilisateur) ON DELETE SET NULL,

    email\_tente VARCHAR(255),

    ip\_adresse INET NOT NULL,

    user\_agent TEXT,

    succes BOOLEAN NOT NULL,

    motif\_echec VARCHAR(50) CHECK (motif\_echec IN (

        'INVALID\_CRED', 'LOCKED', 'NOT\_VERIFIED', 'INACTIVE', 'SUSPICIOUS', 'SESSION\_EXPIRED'

    )),

    type\_auth VARCHAR(20) DEFAULT 'password', -- 'password', 'api\_key', 'sso'

    timestamp TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    localisation VARCHAR(255),

    est\_suspect BOOLEAN DEFAULT false,

    score\_risque INT DEFAULT 0, -- 0-100

    id\_session UUID REFERENCES session\_active(id\_session) ON DELETE SET NULL

);



CREATE INDEX idx\_hist\_utilisateur ON historique\_connexion(id\_utilisateur, timestamp DESC);

CREATE INDEX idx\_hist\_ip ON historique\_connexion(ip\_adresse, timestamp DESC);

CREATE INDEX idx\_hist\_suspect ON historique\_connexion(est\_suspect) WHERE est\_suspect = true;



CREATE TABLE journal\_activite (

    id\_journal UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID REFERENCES utilisateur(id\_utilisateur) ON DELETE SET NULL,

    type\_action VARCHAR(50) NOT NULL, -- 'CREATE', 'UPDATE', 'DELETE', 'VIEW', 'LOGIN', 'LOGOUT'

    categorie VARCHAR(50) NOT NULL, -- 'utilisateur', 'prestataire', 'demande', 'avis', 'config'

    description TEXT NOT NULL,

    entite\_concernee VARCHAR(50), -- Nom de la table/entité

    id\_entite UUID, -- ID de l'entité modifiée

    donnees\_avant JSONB, -- Snapshot avant

    donnees\_apres JSONB, -- Snapshot après

    ip\_adresse INET,

    user\_agent TEXT,

    timestamp TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    id\_session UUID REFERENCES session\_active(id\_session) ON DELETE SET NULL,

    est\_succes BOOLEAN DEFAULT true,

    message\_erreur TEXT

);



CREATE INDEX idx\_journal\_utilisateur ON journal\_activite(id\_utilisateur, timestamp DESC);

CREATE INDEX idx\_journal\_categorie ON journal\_activite(categorie, type\_action);

CREATE INDEX idx\_journal\_entite ON journal\_activite(entite\_concernee, id\_entite);



-- =====================================================

-- 6. VÉRIFICATION \& RÉCUPÉRATION

-- =====================================================



CREATE TABLE token\_verification\_email (

    id\_token UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur) ON DELETE CASCADE,

    token UUID UNIQUE NOT NULL DEFAULT uuid\_generate\_v4(),

    cree\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    expire\_le TIMESTAMP NOT NULL DEFAULT (CURRENT\_TIMESTAMP + INTERVAL '24 hours'),

    est\_utilise BOOLEAN DEFAULT false,

    utilise\_le TIMESTAMP,

    ip\_creation INET,

    navigateur VARCHAR(255),

 

    CONSTRAINT chk\_verif\_expire CHECK (expire\_le > cree\_le)

);



CREATE INDEX idx\_verif\_utilisateur ON token\_verification\_email(id\_utilisateur, est\_utilise);



CREATE TABLE token\_reinitialisation\_mdp (

    id\_token UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur) ON DELETE CASCADE,

    token UUID UNIQUE NOT NULL DEFAULT uuid\_generate\_v4(),

    cree\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    expire\_le TIMESTAMP NOT NULL DEFAULT (CURRENT\_TIMESTAMP + INTERVAL '1 hour'),

    est\_utilise BOOLEAN DEFAULT false,

    utilise\_le TIMESTAMP,

    ip\_creation INET,

    navigateur VARCHAR(255),

 

    CONSTRAINT chk\_reset\_expire CHECK (expire\_le > cree\_le)

);



CREATE INDEX idx\_reset\_utilisateur ON token\_reinitialisation\_mdp(id\_utilisateur, est\_utilise);



-- =====================================================

-- 7. CLÉS API (Services Externes)

-- =====================================================



CREATE TABLE cle\_api (

    id\_cle UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur) ON DELETE CASCADE,

    nom\_cle VARCHAR(100) NOT NULL,

    cle\_hash VARCHAR(255) UNIQUE NOT NULL,

    permissions JSONB DEFAULT '\[]',

    derniere\_utilisation TIMESTAMP,

    nombre\_appels INT DEFAULT 0,

    quota\_journalier INT DEFAULT 1000,

    est\_active BOOLEAN DEFAULT true,

    cree\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    expire\_le TIMESTAMP,

    revoque\_le TIMESTAMP,

    motif\_revocation TEXT

);



CREATE INDEX idx\_cle\_utilisateur ON cle\_api(id\_utilisateur, est\_active);

CREATE INDEX idx\_cle\_hash ON cle\_api(cle\_hash);



-- =====================================================

-- 8. ADMINISTRATION

-- =====================================================



CREATE TABLE admin\_action (

    id\_action UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_admin UUID NOT NULL REFERENCES utilisateur(id\_utilisateur),

    type\_action VARCHAR(50) NOT NULL, -- 'BAN\_USER', 'UNBAN\_USER', 'MODIFY\_ROLE', 'DELETE\_CONTENT', 'UPDATE\_CONFIG'

    cible\_type VARCHAR(50) NOT NULL, -- 'utilisateur', 'prestataire', 'avis', 'parametre'

    cible\_id UUID NOT NULL,

    description TEXT NOT NULL,

    anciennes\_valeurs JSONB,

    nouvelles\_valeurs JSONB,

    justification TEXT NOT NULL,

    est\_reversible BOOLEAN DEFAULT false,

    action\_inverse JSONB, -- Comment annuler l'action

    timestamp TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    ip\_admin INET

);



CREATE INDEX idx\_admin\_admin ON admin\_action(id\_admin, timestamp DESC);

CREATE INDEX idx\_admin\_cible ON admin\_action(cible\_type, cible\_id);



CREATE TABLE moderation\_avis (

    id\_moderation UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_moderateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur),

    type\_contenu VARCHAR(20) NOT NULL CHECK (type\_contenu IN ('avis', 'commentaire', 'signalement', 'profil')),

    id\_contenu UUID NOT NULL,

    auteur\_contenu UUID REFERENCES utilisateur(id\_utilisateur),

    motif\_signalement TEXT NOT NULL,

    decision VARCHAR(20) CHECK (decision IN ('APPROUVE', 'REJETE', 'EN\_ATTENTE', 'ESCALADE')),

    justification TEXT,

    action\_prise VARCHAR(50), -- 'SUPPRESSION', 'AVERTISSEMENT', 'BANNISSEMENT\_TEMP', 'AUCUNE'

    est\_approuve BOOLEAN,

    modere\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    est\_auto BOOLEAN DEFAULT false, -- Modération automatique (IA)

    score\_toxicite FLOAT -- Score 0-1 si modération IA

);



CREATE INDEX idx\_moderation\_moderateur ON moderation\_avis(id\_moderateur, modere\_le DESC);

CREATE INDEX idx\_moderation\_contenu ON moderation\_avis(type\_contenu, id\_contenu);

CREATE INDEX idx\_moderation\_decision ON moderation\_avis(decision) WHERE decision = 'EN\_ATTENTE';



CREATE TABLE parametre\_plateforme (

    id\_param SERIAL PRIMARY KEY,

    cle VARCHAR(100) UNIQUE NOT NULL,

    valeur TEXT NOT NULL,

    categorie VARCHAR(50) NOT NULL CHECK (categorie IN ('securite', 'email', 'general', 'api', 'ui')),

    description TEXT,

    modifiable\_par VARCHAR(20) DEFAULT 'superuser' CHECK (modifiable\_par IN ('superuser', 'staff', 'system')),

    date\_modification TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    modifie\_par UUID REFERENCES utilisateur(id\_utilisateur)

);



CREATE INDEX idx\_param\_categorie ON parametre\_plateforme(categorie);



CREATE TABLE bannissement (

    id\_bannissement UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    id\_utilisateur UUID NOT NULL REFERENCES utilisateur(id\_utilisateur),

    type\_bannissement VARCHAR(20) NOT NULL CHECK (type\_bannissement IN ('TEMPORAIRE', 'PERMANENT', 'IP')),

    raison TEXT NOT NULL,

    preuve JSONB, -- Screenshots, liens, etc.

    decide\_par UUID NOT NULL REFERENCES utilisateur(id\_utilisateur),

    date\_debut TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    date\_fin TIMESTAMP,

    est\_permanent BOOLEAN DEFAULT false,

    est\_leve BOOLEAN DEFAULT false,

    leve\_par UUID REFERENCES utilisateur(id\_utilisateur),

    leve\_le TIMESTAMP,

    appel\_possible BOOLEAN DEFAULT true,

 

    CONSTRAINT chk\_ban\_dates CHECK (

        (est\_permanent = true AND date\_fin IS NULL) OR

        (est\_permanent = false AND date\_fin > date\_debut)

    )

);



CREATE INDEX idx\_bannissement\_utilisateur ON bannissement(id\_utilisateur, est\_leve);

CREATE INDEX idx\_bannissement\_actif ON bannissement(date\_fin) WHERE est\_leve = false;



CREATE TABLE alerte\_securite (

    id\_alerte UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    niveau VARCHAR(20) NOT NULL CHECK (niveau IN ('CRITIQUE', 'HAUT', 'MOYEN', 'FAIBLE', 'INFO')),

    categorie VARCHAR(50) NOT NULL, -- 'BRUTE\_FORCE', 'NOUVELLE\_IP', 'PRIVILEGE\_ESCALATION', 'DATA\_EXPORT'

    titre VARCHAR(255) NOT NULL,

    description TEXT NOT NULL,

    donnees\_contexte JSONB, -- IP, utilisateurs concernés, etc.

    est\_lue BOOLEAN DEFAULT false,

    traite\_par UUID REFERENCES utilisateur(id\_utilisateur),

    traite\_le TIMESTAMP,

    action\_prise TEXT,

    cree\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE INDEX idx\_alerte\_niveau ON alerte\_securite(niveau, est\_lue) WHERE est\_lue = false;

CREATE INDEX idx\_alerte\_categorie ON alerte\_securite(categorie, cree\_le DESC);



CREATE TABLE statistique\_admin (

    id\_stat UUID PRIMARY KEY DEFAULT uuid\_generate\_v4(),

    type\_stat VARCHAR(50) NOT NULL, -- 'INSCRIPTIONS\_JOUR', 'CONNEXIONS\_ECHOUEES', 'AVIS\_MODERES'

    periode VARCHAR(20) NOT NULL CHECK (periode IN ('JOUR', 'SEMAINE', 'MOIS', 'ANNEE')),

    date\_debut DATE NOT NULL,

    date\_fin DATE NOT NULL,

    donnees JSONB NOT NULL,

    calcule\_le TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

    est\_publie BOOLEAN DEFAULT false

);



CREATE INDEX idx\_stat\_type\_periode ON statistique\_admin(type\_stat, periode, date\_debut);



-- =====================================================

-- 9. DONNÉES INITIALES

-- =====================================================



INSERT INTO role (id\_role, nom\_role, description, niveau\_hierarchique, permissions\_json) VALUES

(1, 'Administrateur', 'Gestion complète de la plateforme', 1, '\["all"]'),

(2, 'Prestataire', 'Propose des services', 2, '\["read", "create\_service", "update\_own"]'),

(3, 'Demandeur', 'Demande des services', 3, '\["read", "create\_request", "update\_own"]');



INSERT INTO permission (code\_permission, nom\_permission, module, description) VALUES

('user\_view', 'Voir utilisateurs', 'utilisateurs', 'Consulter la liste des utilisateurs'),

('user\_create', 'Créer utilisateurs', 'utilisateurs', 'Créer de nouveaux utilisateurs'),

('user\_update', 'Modifier utilisateurs', 'utilisateurs', 'Modifier les informations utilisateurs'),

('user\_delete', 'Supprimer utilisateurs', 'utilisateurs', 'Désactiver/supprimer des utilisateurs'),

('user\_ban', 'Bannir utilisateurs', 'utilisateurs', 'Bannir temporairement ou définitivement'),

('role\_manage', 'Gérer les rôles', 'utilisateurs', 'Attribuer/modifier les rôles'),

('config\_view', 'Voir configuration', 'configuration', 'Voir les paramètres système'),

('config\_edit', 'Modifier configuration', 'configuration', 'Modifier les paramètres système'),

('moderation\_view', 'Voir modération', 'moderation', 'Accéder à l''interface de modération'),

('moderation\_execute', 'Exécuter modération', 'moderation', 'Modérer du contenu'),

('stats\_view', 'Voir statistiques', 'statistiques', 'Consulter les statistiques'),

('alert\_manage', 'Gérer alertes', 'securite', 'Gérer les alertes de sécurité');



-- Associer permissions au rôle Admin

INSERT INTO role\_permission (id\_role, id\_permission, attribue\_par)

SELECT 1, id\_permission, NULL FROM permission;



-- Créer superuser initial (mot de passe à changer)

-- INSERT INTO utilisateur (email, mot\_de\_passe\_hash, nom, prenom, id\_role, est\_staff, est\_superuser, est\_email\_verifie)

-- VALUES ('admin@plateforme.local', '\[HASH\_A\_GENERER]', 'Admin', 'Système', 1, true, true, true);
