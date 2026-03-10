# Content from checklist_groupe1.md

# ✅ Checklist — Groupe 1 : Core / Authentification

> **Approche :** ENUM + Permissions Applicatives (RBAC Logique)
> **Stack :** Django 6.0.3 + DRF + SimpleJWT + PostgreSQL 17
> **Délai estimé :** 7–10 jours

---

## 1. 🗄️ Base de Données & Modèles

- [x] Créer le type ENUM `role_type` (`admin`, `contractor`, `customer`)
- [x] Table `wilaya` — Référentiel géographique (wilayas)
- [x] Table `commune` — Communes liées aux wilayas
- [x] Table `utilisateur` — Modèle personnalisé (`AbstractBaseUser` + `PermissionsMixin`)
  - [x] UUID comme clé primaire
  - [x] Email comme `USERNAME_FIELD`
  - [x] Champ `role` ENUM (CharField + TextChoices)
  - [x] Flags : `est_actif`, `est_staff`, `est_superuser`
- [x] Table `profil` — OneToOne vers Utilisateur (bio, commune)
- [x] Table `historique_connexion` — Audit des connexions (IP, succès/échec)
- [x] Table `token_reinitialisation_mdp` — Tokens de reset mot de passe
- [x] Tables Django M2M — `utilisateur_groups`, `utilisateur_user_permissions`

**Fichiers :**
- [x] `accounts/models.py` — Wilaya, Commune, Utilisateur (+ RoleChoices), Profil, HistoriqueConnexion, TokenReinitialisationMdp
- [x] `schema.sql` — Script SQL complet + données seed

---

## 2. 🔐 Authentification (JWT)

- [x] Endpoint `POST /api/auth/register/` — Inscription (customer ou contractor)
- [x] Endpoint `POST /api/auth/login/` — Connexion JWT (access + refresh tokens)
- [x] Endpoint `GET /api/auth/me/` — Infos utilisateur connecté + profil
- [x] Endpoint `POST /api/auth/token/refresh/` — Rafraîchir le token
- [x] Payload JWT enrichi (role, nom, prenom dans le token)

**Fichiers :**
- [x] `accounts/views.py` — RegisterView, CustomTokenObtainPairView, MeView
- [x] `accounts/urls.py` — Routes `/api/auth/*`

---

## 3. 🔑 Réinitialisation Mot de Passe

- [x] Endpoint `POST /api/auth/password-reset/` — Demande de reset (génère token)
- [x] Endpoint `POST /api/auth/password-reset/confirm/` — Confirme avec token + nouveau mdp
- [x] Protection anti-réutilisation (`est_utilise`)
- [x] Expiration du token (1 heure)

**Fichiers :**
- [x] `accounts/serializers.py` — PasswordResetRequestSerializer, PasswordResetConfirmSerializer

---

## 4. 🛡️ Permissions (RBAC Logique)

- [x] `IsAdminRole` — Accès réservé aux administrateurs
- [x] `IsContractor` — Accès réservé aux prestataires
- [x] `IsCustomer` — Accès réservé aux demandeurs
- [x] `IsContractorOrAdmin` — Prestataires + admins
- [x] `HasModulePermission` — Permissions Django natives (PermissionsMixin)

**Fichier :**
- [x] `accounts/permissions.py`

---

## 5. 📊 Audit & Signaux

- [x] Signal `user_logged_in` → log connexion réussie (IP + utilisateur)
- [x] Signal `user_login_failed` → log tentative échouée
- [x] Extraction IP (support `X-Forwarded-For` pour proxies)

**Fichier :**
- [x] `accounts/signals.py`

---

## 6. ⚙️ Sérialiseurs

- [x] `UtilisateurSerializer` — Lecture des données utilisateur (+ profil imbriqué)
- [x] `ProfilSerializer` — Données du profil (bio, commune)
- [x] `RegisterSerializer` — Inscription avec validation du rôle
- [x] `CustomTokenObtainPairSerializer` — JWT avec données enrichies

**Fichier :**
- [x] `accounts/serializers.py`

---

## 7. 🖥️ Administration Django

- [x] `UtilisateurAdmin` — Liste, filtres, recherche, fieldsets
- [x] `ProfilInline` — Profil affiché dans la page utilisateur
- [x] `WilayaAdmin` / `CommuneAdmin` — Gestion géolocalisation
- [x] `HistoriqueConnexionAdmin` — Lecture seule (audit)
- [x] `TokenReinitialisationMdpAdmin` — Suivi des tokens

**Fichier :**
- [x] `accounts/admin.py`

---

## 8. 🌱 Données Initiales (Seed)

- [x] Commande `python manage.py setup_initial_data`
  - [x] Wilaya Tiaret (code 14)
  - [x] 3 communes (Tiaret Centre, Sougueur, Frenda)
  - [x] Superuser admin (`admin@tiaret.dz` / `admin123`)
  - [x] Profil vide pour l'admin

**Fichier :**
- [x] `accounts/management/commands/setup_initial_data.py`

---

## 9. ⚙️ Configuration Django

- [x] `AUTH_USER_MODEL = 'accounts.Utilisateur'`
- [x] Configuration SimpleJWT (access/refresh lifetimes)
- [x] CORS headers configurés
- [x] Route include dans `config/urls.py`

**Fichier :**
- [x] `config/settings.py`

---

## 10. � Documentation API (Swagger / OpenAPI)

- [x] Installation de `drf-spectacular`
- [x] Configuration `SPECTACULAR_SETTINGS` dans `settings.py`
- [x] Endpoint `GET /api/docs/` — **Swagger UI** (interface interactive)
- [x] Endpoint `GET /api/redoc/` — **ReDoc** (documentation lisible)
- [x] Endpoint `GET /api/schema/` — Téléchargement du schéma OpenAPI (YAML)

> **👉 Partager ce lien aux 10 autres groupes :** `http://localhost:8000/api/docs/`

**Fichiers :**
- [x] `config/settings.py` — `drf_spectacular` dans INSTALLED_APPS + SPECTACULAR_SETTINGS
- [x] `config/urls.py` — Routes `/api/docs/`, `/api/redoc/`, `/api/schema/`

---

## 11. �📝 Rapport Académique

- [x] Chapitre 1 — G1 description mise à jour (ENUM au lieu de RBAC)
- [x] Chapitre 2 §2.3.1 — Justification du choix ENUM vs RBAC (tableau comparatif)
- [x] Chapitre 2 §2.3.2 — MCD mis à jour (sans tables ROLE/PERMISSION)
- [x] Chapitre 2 §2.3.3 — MLD mis à jour
- [x] Chapitre 3 §3.3.1 — Code modèle avec TextChoices
- [x] Chapitre 3 §3.3.2 — Code permissions avec comparaison de chaîne
- [x] Chapitre 3 §3.6.2 — Perspective : migration vers RBAC physique

**Fichiers :**
- [x] `chapitre1_contexte_et_outils.md`
- [x] `chapitre2_analyse_et_conception.md`
- [x] `chapitre3_realisation_et_tests.md`

---

## 📁 Récapitulatif des Fichiers Groupe 1

```
A1/
├── accounts/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py              ✅ Modèles (Utilisateur, Profil, etc.)
│   ├── serializers.py         ✅ Sérialiseurs DRF
│   ├── views.py               ✅ Vues API (Register, Login, Me, Reset)
│   ├── urls.py                ✅ Routes /api/auth/*
│   ├── permissions.py         ✅ Permissions basées sur les rôles
│   ├── signals.py             ✅ Audit des connexions
│   ├── admin.py               ✅ Panel d'administration
│   ├── tests.py               ⬜ À compléter (optionnel)
│   └── management/
│       └── commands/
│           └── setup_initial_data.py  ✅ Seed data
├── config/
│   ├── settings.py            ✅ Configuration (JWT, CORS, Swagger)
│   └── urls.py                ✅ Routeur principal + /api/docs/
├── schema.sql                 ✅ Script SQL complet
├── chapitre1_contexte_et_outils.md    ✅
├── chapitre2_analyse_et_conception.md ✅
├── chapitre3_realisation_et_tests.md  ✅
└── checklist_groupe1.md       ✅ Ce fichier
```

> **Statut Groupe 1 : ✅ COMPLET** — Tous les fichiers sont créés et cohérents (ENUM + permissions applicatives + Swagger).
> 
> **URLs pour les autres groupes :**
> - Swagger UI : `http://localhost:8000/api/docs/`
> - ReDoc : `http://localhost:8000/api/redoc/`
> - Admin : `http://localhost:8000/admin/`


# Content from checklist_groupe2.md

# ✅ Checklist — Groupe 2 : Prestataire (Service Provider)

> **Approche :** CRUD + Vérification Admin + Intégration Groupe 1
> **Stack :** Django 6.0.3 + DRF + SimpleJWT + PostgreSQL 17
> **Délai estimé :** Semaines 2–5

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `categorie_service` — Catégories de services (nom_fr, nom_ar, nom_en, icône)
- [x] Table `prestataire` — Profil étendu du prestataire
  - [x] UUID comme clé primaire
  - [x] OneToOne vers `utilisateur` (FK)
  - [x] Champs : `nom_entreprise`, `description`, `experience_annees`
  - [x] `est_verifie` (validation admin)
  - [x] `certifications` (ArrayField PostgreSQL)
  - [x] `communes_couvertes` (ArrayField d'IDs communes)
- [x] Table `service_offre` — Services proposés par un prestataire
  - [x] FK vers `prestataire` et `categorie_service`
  - [x] `prix_dzd`, `duree_estimee_minutes`, `est_disponible`
- [x] Table `disponibilite` — Créneaux de disponibilité hebdomadaire
  - [x] `jour_semaine` (0=Lundi … 6=Dimanche)
  - [x] `heure_debut`, `heure_fin`, `est_disponible`
- [x] Table `document_prestataire` — Documents de vérification
  - [x] `type_document` (carte_identite, diplome, certificat)
  - [x] `fichier_url`, `est_verifie`

**Fichiers :**
- [x] `prestataires/models.py` — CategorieService, Prestataire, ServiceOffre, Disponibilite, DocumentPrestataire
- [x] `schema.sql` — Script SQL mis à jour

---

## 2. 🔌 Endpoints API

- [x] `POST /api/prestataire/register/` — Inscription prestataire (rôle contractor requis)
- [x] `GET /api/prestataire/me/` — Obtenir son profil prestataire
- [x] `PUT /api/prestataire/me/` — Mettre à jour son profil
- [x] `POST /api/prestataire/services/` — Ajouter un service
- [x] `GET /api/prestataire/services/` — Lister ses services
- [x] `PUT /api/prestataire/services/{id}/` — Modifier un service
- [x] `DELETE /api/prestataire/services/{id}/` — Supprimer un service
- [x] `GET /api/prestataire/availability/` — Voir ses disponibilités
- [x] `PUT /api/prestataire/availability/set/` — Définir ses disponibilités
- [x] `GET /api/prestataire/verif-status/` — Statut de vérification
- [x] `GET /api/prestataire/categories/` — Lister les catégories actives
- [x] `GET /api/admin/prestataires/` — Liste tous les prestataires (admin)
- [x] `PUT /api/admin/prestataires/{id}/verify/` — Vérifier un prestataire (admin)

**Fichiers :**
- [x] `prestataires/views.py` — Vues API (12+ endpoints)
- [x] `prestataires/urls.py` — Routes `/api/prestataire/*`
- [x] `prestataires/urls_admin.py` — Routes `/api/admin/prestataires/*`

---

## 3. ⚙️ Sérialiseurs

- [x] `CategorieServiceSerializer` — Lecture/écriture catégories
- [x] `PrestaireReadSerializer` — Lecture complète du profil (avec données utilisateur)
- [x] `PrestataireRegisterSerializer` — Inscription (validation rôle contractor)
- [x] `PrestataireUpdateSerializer` — Mise à jour du profil
- [x] `ServiceOffreSerializer` — CRUD services (avec nom catégorie imbriqué)
- [x] `DisponibiliteSerializer` — CRUD disponibilités (avec label jour)
- [x] `DocumentPrestataireSerializer` — Upload documents
- [x] `PrestataireVerifySerializer` — Vérification admin

**Fichier :**
- [x] `prestataires/serializers.py`

---

## 4. 🛡️ Permissions & Sécurité

- [x] Utilisation de `IsContractor` (Groupe 1) pour les endpoints prestataire
- [x] Utilisation de `IsAdminRole` (Groupe 1) pour les endpoints admin
- [x] FK vers `utilisateur` (Groupe 1) — OneToOne
- [x] Validation du rôle à l'inscription (seuls les `contractor` peuvent s'inscrire)
- [x] Test avec JWT tokens

---

## 5. 🖥️ Administration Django

- [x] `CategorieServiceAdmin` — Filtres, recherche
- [x] `PrestataireAdmin` — Avec inlines (services, disponibilités, documents)
- [x] `ServiceOffreAdmin` — Filtres par catégorie et disponibilité
- [x] `DisponibiliteAdmin` — Filtres par jour
- [x] `DocumentPrestataireAdmin` — Filtres par type et vérification

**Fichier :**
- [x] `prestataires/admin.py`

---

## 6. 📊 Documentation API (Swagger)

- [x] Tag `Prestataire` ajouté dans `SPECTACULAR_SETTINGS`
- [x] Endpoints visibles dans Swagger UI (`/api/docs/`)

---

## 7. 📝 Rapport Académique

- [x] Chapitre 1 — Description du module G2 mise à jour
- [x] Chapitre 2 — MCD/MLD mis à jour avec entités Groupe 2
- [x] Chapitre 3 — Implémentation détaillée (modèles, vues, permissions)

**Fichiers :**
- [x] `chapitre1_contexte_et_outils.md`
- [x] `chapitre2_analyse_et_conception.md`
- [x] `chapitre3_realisation_et_tests.md`

---

## 📁 Récapitulatif des Fichiers Groupe 2

```
A2/
├── prestataires/
│   ├── __init__.py
│   ├── apps.py               ✅ Configuration app
│   ├── models.py              ✅ 5 modèles (Categorie, Prestataire, Service, Dispo, Document)
│   ├── serializers.py         ✅ 8 sérialiseurs DRF
│   ├── views.py               ✅ 12+ vues API
│   ├── urls.py                ✅ Routes /api/prestataire/*
│   ├── urls_admin.py          ✅ Routes /api/admin/prestataires/*
│   └── admin.py               ✅ Panel d'administration
├── config/
│   ├── settings.py            ✅ App enregistrée + tag Swagger
│   └── urls.py                ✅ Routes incluses
├── schema.sql                 ✅ Script SQL mis à jour
├── checklist_groupe2.md       ✅ Ce fichier
```

> **Statut Groupe 2 : ✅ COMPLET** — Tous les fichiers sont créés et cohérents avec Groupe 1 (Auth + Permissions).


# Content from checklist_groupe3.md

# ✅ Checklist — Groupe 3 : Demandeur + Commandes

> **Approche :** CRUD + Workflow Commandes + Propositions + Favoris
> **Stack :** Django 6.0.3 + DRF + SimpleJWT + PostgreSQL 17
> **Délai estimé :** Semaines 2–5

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `demandeur` — Profil étendu du demandeur
  - [x] UUID comme clé primaire
  - [x] OneToOne vers `utilisateur` (FK)
  - [x] `communes_favoris` (ArrayField d'IDs communes)
- [x] Table `commande` — Demande de service / réservation
  - [x] FK vers `demandeur`, `prestataire` (nullable), `categorie_service`, `commune`
  - [x] `statut` ENUM : demandee, acceptee, en_cours, terminee, annulee, refusee
  - [x] `budget_dzd`, `adresse_detaillee`, `date_souhaitee`, `heure_souhaitee`
  - [x] `photos` (ArrayField)
- [x] Table `proposition` — Offres de prestataires sur une commande
  - [x] FK vers `commande` et `prestataire`
  - [x] `prix_propose_dzd`, `message`
  - [x] `statut` : en_attente, acceptee, refusee
  - [x] Contrainte UNIQUE(commande, prestataire)
- [x] Table `suivi_commande` — Historique/timeline d'une commande
  - [x] FK vers `commande` et `utilisateur` (qui a fait l'action)
  - [x] `statut`, `commentaire`, `date_heure`
- [x] Table `favoris` — Prestataires/services sauvegardés
  - [x] FK vers `demandeur`, `prestataire` (nullable), `service_offre` (nullable)
  - [x] Contrainte UNIQUE(demandeur, prestataire, service)

**Fichiers :**
- [x] `commandes/models.py` — Demandeur, Commande, Proposition, SuiviCommande, Favoris
- [x] `schema.sql` — Script SQL mis à jour

---

## 2. 🔌 Endpoints API

- [x] `POST /api/demandeur/register/` — Inscription demandeur (rôle customer requis)
- [x] `GET /api/demandeur/me/` — Obtenir son profil demandeur
- [x] `POST /api/commandes/` — Créer une commande
- [x] `GET /api/commandes/` — Lister ses commandes (demandeur) / commandes ouvertes (prestataire)
- [x] `GET /api/commandes/{id}/` — Détails d'une commande
- [x] `PUT /api/commandes/{id}/` — Modifier une commande
- [x] `DELETE /api/commandes/{id}/` — Annuler une commande (soft delete → statut annulée)
- [x] `POST /api/commandes/{id}/propositions/` — Soumettre une proposition (prestataire)
- [x] `PUT /api/commandes/{id}/accept-proposition/` — Accepter une proposition (demandeur)
- [x] `PUT /api/commandes/{id}/status/` — Mettre à jour le statut (demandeur ou prestataire)
- [x] `GET /api/search/` — Recherche de services (public, filtres: q, categorie, commune, prix)
- [x] `POST /api/favoris/` — Ajouter un favori
- [x] `DELETE /api/favoris/{id}/` — Supprimer un favori

**Fichiers :**
- [x] `commandes/views.py` — Vues API (13+ endpoints)
- [x] `commandes/urls.py` — Routes `/api/demandeur/*`, `/api/commandes/*`, `/api/favoris/*`, `/api/search/`

---

## 3. ⚙️ Sérialiseurs

- [x] `DemandeurReadSerializer` — Lecture complète (avec données utilisateur)
- [x] `DemandeurRegisterSerializer` — Inscription (validation rôle customer)
- [x] `CommandeReadSerializer` — Lecture avec propositions et suivi imbriqués
- [x] `CommandeCreateSerializer` — Création (avec suivi initial automatique)
- [x] `CommandeUpdateSerializer` — Mise à jour partielle
- [x] `CommandeStatusSerializer` — Changement de statut
- [x] `PropositionSerializer` — Lecture proposition (avec détails prestataire)
- [x] `PropositionCreateSerializer` — Création proposition
- [x] `AcceptPropositionSerializer` — Acceptation d'une proposition
- [x] `SuiviCommandeSerializer` — Lecture historique
- [x] `FavorisSerializer` — CRUD favoris

**Fichier :**
- [x] `commandes/serializers.py`

---

## 4. 🔄 Workflow Commande (Machine à États)

```
demandee → acceptee → en_cours → terminee
    │          │          │
    ▼          ▼          ▼
 annulee    refusee    annulee
```

- [x] Création → statut `demandee` + entrée suivi automatique
- [x] Proposition acceptée → statut `acceptee` + prestataire affecté + autres propositions refusées
- [x] Mise à jour statut par demandeur ou prestataire assigné
- [x] Annulation (DELETE) → soft delete (statut `annulee`) + entrée suivi
- [x] Chaque changement de statut crée une entrée `SuiviCommande`

---

## 5. 🛡️ Permissions & Sécurité

- [x] Utilisation de `IsCustomer` (Groupe 1) pour les endpoints demandeur
- [x] Utilisation de `IsContractor` (Groupe 1) pour les propositions
- [x] FK vers `utilisateur` (Groupe 1) — OneToOne
- [x] Validation du rôle à l'inscription
- [x] Vérification ownership (demandeur ne voit que ses commandes)
- [x] Vérification contextuelle pour mise à jour statut (demandeur OU prestataire assigné)
- [x] Test avec JWT tokens

---

## 6. 🖥️ Administration Django

- [x] `DemandeurAdmin` — Recherche par email/nom
- [x] `CommandeAdmin` — Filtres (statut, catégorie, commune) + inlines (propositions, suivi)
- [x] `PropositionAdmin` — Filtres par statut
- [x] `SuiviCommandeAdmin` — Historique lecture seule
- [x] `FavorisAdmin` — Recherche par email

**Fichier :**
- [x] `commandes/admin.py`

---

## 7. 🔍 Recherche de Services

- [x] Endpoint public `GET /api/search/`
- [x] Filtre par mot-clé (`q`) — recherche dans titre et description
- [x] Filtre par catégorie (`categorie`)
- [x] Filtre par commune (`commune`) — via `communes_couvertes` du prestataire
- [x] Filtre par prix min/max (`prix_min`, `prix_max`)

---

## 8. 📊 Documentation API (Swagger)

- [x] Tag `Commandes` ajouté dans `SPECTACULAR_SETTINGS`
- [x] Endpoints visibles dans Swagger UI (`/api/docs/`)

---

## 9. 📝 Rapport Académique

- [x] Chapitre 1 — Description du module G3 mise à jour
- [x] Chapitre 2 — MCD/MLD mis à jour avec entités Groupe 3
- [x] Chapitre 3 — Implémentation détaillée (workflow, modèles, vues)

**Fichiers :**
- [x] `chapitre1_contexte_et_outils.md`
- [x] `chapitre2_analyse_et_conception.md`
- [x] `chapitre3_realisation_et_tests.md`

---

## 📁 Récapitulatif des Fichiers Groupe 3

```
A2/
├── commandes/
│   ├── __init__.py
│   ├── apps.py               ✅ Configuration app
│   ├── models.py              ✅ 5 modèles (Demandeur, Commande, Proposition, Suivi, Favoris)
│   ├── serializers.py         ✅ 11 sérialiseurs DRF
│   ├── views.py               ✅ 13+ vues API
│   ├── urls.py                ✅ Routes /api/demandeur/*, /api/commandes/*, /api/favoris/*, /api/search/
│   └── admin.py               ✅ Panel d'administration
├── config/
│   ├── settings.py            ✅ App enregistrée + tag Swagger
│   └── urls.py                ✅ Routes incluses
├── schema.sql                 ✅ Script SQL mis à jour
├── checklist_groupe3.md       ✅ Ce fichier
```

> **Statut Groupe 3 : ✅ COMPLET** — Tous les fichiers sont créés. Intégration complète avec Groupe 1 (Auth) et Groupe 2 (Prestataire).


# Content from checklist_groupe4.md

# Checklist — Groupe 4 : Avis & Feedback

## 1. Base de Données & Modèles (✅ Terminé)
- [x] Création du modèle `Avis` (avec validation note 1-5 et `est_verifie`)
- [x] Contrainte d'unicité sur `(commande, id_auteur)`
- [x] Validation dans `clean()` pour s'assurer que `commande.statut == 'terminee'`
- [x] Création du modèle `ReponseAvis` (OneToOne avec Avis)
- [x] Création du modèle `Signalement` (avec motifs et statuts)
- [x] Création du modèle `StatistiquesPrestataire` (cache des notes)
- [x] Intégration dans `schema.sql` (avec clés étrangères et index)
- [x] Exécution des migrations Django

## 2. API & Serializers (✅ Terminé)
- [x] `AvisCreateSerializer` (validation commande terminée)
- [x] `AvisReadSerializer` (avec noms auteur/cible et réponse incluse)
- [x] `AvisUpdateSerializer` (validation note 1-5)
- [x] `ReponseAvisCreateSerializer`
- [x] `SignalementCreateSerializer` (empêcher l'auto-signalement)
- [x] `SignalementAdminSerializer`
- [x] `PrestataireStatsSerializer`

## 3. Vues & Endpoints (✅ Terminé)
- [x] **Demandeurs :**
  - [x] `POST /api/avis/` : Créer un avis
  - [x] `GET /api/avis/` : Lister ses avis
  - [x] `GET /api/avis/commande/<id>/` : Voir l'avis d'une commande
  - [x] `GET/PUT/DELETE /api/avis/<id>/` : Gérer son avis
- [x] **Prestataires :**
  - [x] `GET /api/avis/prestataire/<id>/` : Voir les avis publics
  - [x] `GET /api/prestataire/<id>/stats/` : Obtenir les statistiques agrégées en temps réel
  - [x] `POST/PUT /api/avis/<id>/reponse/` : Répondre à un avis
- [x] **Modération (Signalements) :**
  - [x] `POST /api/avis/<id>/signaler/` : Signaler un avis
  - [x] `GET /api/admin/avis/signalements/` : Lister les signalements (Admin)
  - [x] `PUT /api/admin/avis/signalements/<id>/` : Traiter un signalement (Admin)
- [x] **Documentation API (Swagger) :**
  - [x] Endpoints visibles dans Swagger UI (`/api/docs/`) avec les tags applicables (`@extend_schema`)

## 4. Sécurité & Permissions (✅ Terminé)
- [x] `IsReviewOwner` : Seul l'auteur peut modifier/supprimer son avis
- [x] `CanEditReview` : Modification possible uniquement pendant 7 jours
- [x] `CanRespondToReview` : Seul le prestataire de la commande peut répondre
- [x] `IsAdminRole` : Sécurisation des endpoints de modération

## 5. Administration Django (✅ Terminé)
- [x] Enregistrement de `Avis` avec filtres et inlines (`ReponseAvisInline`)
- [x] Enregistrement de `ReponseAvis`
- [x] Enregistrement de `Signalement` avec actions d'administration (approuver/rejeter)
- [x] Enregistrement de `StatistiquesPrestataire`

## 6. Documentation & Rapports (✅ Terminé)
- [x] `rapport_groupe4_chapitre1.md` : Contexte, Objectifs et Technologies
- [x] `rapport_groupe4_chapitre2.md` : Analyse UML (Cas d'utilisation, Séquence, Classes) et MERISE
- [x] `rapport_groupe4_chapitre3.md` : Implémentation, API Endpoint et Tests

## 7. Tests d'Intégration (✅ Terminé)
- [x] Test du workflow complet `tests/test_avis_integration.py`
- [x] Vérification de la création d'avis limités à "terminee"
- [x] Vérification des réponses et de la modération (Signaler -> Admin Traite)


# Content from checklist_groupe5.md

# ✅ Checklist — Groupe 5 : Messagerie Interne (Chat)

> **Approche :** API Polling (Simple & Fiable) + Notifications
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17
> **Délai estimé :** 7–10 jours
> **Dépendances :** Groupe 1 (Auth), Groupe 3 (Commandes)

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `message` — Messages de chat
  - [x] UUID comme clé primaire
  - [x] FK vers `commande` (Groupe 3)
  - [x] FK vers `utilisateur` (Groupe 1) × 2 (expéditeur + destinataire)
  - [x] Champs : `contenu`, `est_lu`, `date_envoi`, `date_lecture`
  - [x] `type_message` ('text', 'image', 'file')
  - [x] `piece_jointe_url` (pour images/fichiers)
  - [x] `est_supprime` (soft delete)
- [x] Table `conversation` — Cache pour liste rapide (optionnel)
  - [x] FK vers `commande`
  - [x] `id_participant_1`, `id_participant_2`
  - [x] `dernier_message_id`, `dernier_message_date`
  - [x] `non_lu_compteur`
- [x] Table `signalement_message` — Signaler messages inappropriés
  - [x] FK vers `message`
  - [x] FK vers `utilisateur` (signaleur)
  - [x] `motif` ('spam', 'harcelement', 'inapproprie')
  - [x] `statut` ('en_attente', 'traite', 'rejete')
- [x] Table `notification` — Notifications push
  - [x] FK vers `utilisateur`
  - [x] FK vers `message`
  - [x] `type_notification` ('nouveau_message', 'message_lu')
  - [x] `est_lue`, `created_at`

**Fichiers :**
- [x] `chat/models.py` — 4 modèles (Message, Conversation, Signalement, Notification)
- [x] `schema.sql` — Script SQL mis à jour avec index

---

## 2. 🔌 API Endpoints (Messages)

- [x] `GET /api/chat/conversations/` — Lister toutes les conversations
- [x] `GET /api/chat/conversations/{commande_id}/` — Détails conversation
- [x] `GET /api/chat/messages/{commande_id}/` — Historique messages
- [x] `POST /api/chat/messages/` — Envoyer un nouveau message
- [x] `PUT /api/chat/messages/{id}/` — Modifier son message
- [x] `DELETE /api/chat/messages/{id}/` — Supprimer (soft delete)
- [x] `PUT /api/chat/messages/{id}/read/` — Marquer comme lu
- [x] `PUT /api/chat/messages/{commande_id}/read-all/` — Tout marquer lu

**Fichiers :**
- [x] `chat/views.py` — 8+ vues API
- [x] `chat/urls.py` — Routes `/api/chat/*`

---

## 3. 🔌 API Endpoints (Notifications & Modération)

- [x] `GET /api/chat/notifications/` — Liste notifications
- [x] `PUT /api/chat/notifications/{id}/read/` — Marquer notification lue
- [x] `PUT /api/chat/notifications/read-all/` — Tout marquer lu
- [x] `POST /api/chat/messages/{id}/signaler/` — Signaler message
- [x] `GET /api/admin/chat/signalements/` — Liste signalements (Admin)
- [x] `PUT /api/admin/chat/signalements/{id}/` — Traiter signalement (Admin)

**Fichiers :**
- [x] `chat/views.py`
- [x] `chat/urls.py`
- [x] `chat/urls_admin.py` — Routes admin

---

## 4. ⚙️ Sérialiseurs

- [x] `MessageSerializer` — Lecture/écriture messages (avec `est_moi`)
- [x] `ConversationSerializer` — Liste conversations (avec dernier message)
- [x] `NotificationSerializer` — Notifications
- [x] `SignalementMessageSerializer` — Signaler message
- [x] `SignalementAdminSerializer` — Modération admin

**Fichier :**
- [x] `chat/serializers.py` — 5-6 sérialiseurs

---

## 5. 🛡️ Permissions & Sécurité

- [x] `IsMessageOwner` — Seul l'expéditeur peut modifier/supprimer
- [x] `IsMessageDestinataire` — Seul le destinataire peut marquer lu
- [x] `IsConversationParticipant` — Vérifier participation à la conversation
- [x] `CanAccessCommandeChat` — Vérifier lien avec commande (demandeur OU prestataire)
- [x] Réutilisation de `IsAdminRole` (Groupe 1) pour modération

**Fichiers :**
- [x] `chat/permissions.py` — 4-5 classes personnalisées
- [x] Réutilisation de `accounts/permissions.py` (Groupe 1)

---

## 6. 🔄 Workflow Messagerie

- [x] Création commande → Conversation auto-créée
- [x] Message envoyé → Notification créée pour destinataire
- [x] Destinataire ouvre chat → Messages marqués comme lus
- [x] Message inapproprié → Utilisateur peut signaler
- [x] Admin modère → Approuve/Rejette/Supprime
- [x] Message supprimé → Soft delete (`est_supprime = true`)

**Fichier :**
- [x] `chat/signals.py` — Signaux Django (auto-création conversation)

---

## 7. 🖥️ Administration Django

- [x] `MessageAdmin` — Liste messages, filtres par commande
- [x] `ConversationAdmin` — Liste conversations, dernier message
- [x] `SignalementMessageAdmin` — Actions (approuver/rejeter)
- [x] `NotificationAdmin` — Notifications, filtres par statut

**Fichier :**
- [x] `chat/admin.py` — 4 classes admin

---

## 8. ⚙️ Configuration Django

- [x] Création de l'application `chat`
- [x] Ajout de `chat` dans `INSTALLED_APPS`
- [x] Inclusion des routes `/api/chat/` dans le routeur principal
- [x] Inclusion des routes `/api/admin/chat/` pour admin

**Fichiers :**
- [x] `config/settings.py` — Application enregistrée
- [x] `config/urls.py` — Point d'entrée ajouté

---

## 9. 📊 Intégration Frontend (Groupes 6-7)

- [x] Documentation Swagger (`/api/docs/`) — Tags `Chat`, `ChatAdmin`
- [x] Guide d'intégration pour Groupe 6 (Web React)
- [x] Guide d'intégration pour Groupe 7 (Mobile React Native)
- [x] Exemples de requêtes (Polling toutes les 3 secondes)

**Fichiers :**
- [x] `CHAT_INTEGRATION_GUIDE.md` — Documentation pour frontend

---

## 10. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte, Objectifs, Dépendances (G1, G3)
- [x] Chapitre 2 — MCD/MLD, Diagrammes (Séquence: Envoyer Message)
- [x] Chapitre 3 — Implémentation, API, Polling vs WebSocket, Sécurité

**Fichiers :**
- [x] `rapport_groupe5_chapitre1.md`
- [x] `rapport_groupe5_chapitre2.md`
- [x] `rapport_groupe5_chapitre3.md`

---

## 11. ⚠️ Contraintes & Validations

- [x] `CHECK (id_expediteur != id_destinataire)` — On ne peut pas s'envoyer à soi-même
- [x] `UNIQUE(id_commande, id_expediteur, id_destinataire)` — Éviter doublons
- [x] Validation : Utilisateur doit être demandeur OU prestataire de la commande
- [x] Validation : Message vide refusé (`contenu` requis)
- [x] Soft delete : `est_supprime = true` au lieu de suppression physique

---

## 📁 Récapitulatif des Fichiers Groupe 5

```
A2/
├── chat/
│   ├── __init__.py
│   ├── apps.py                ✅ Configuration de l'app
│   ├── models.py              ✅ 4 modèles (Message, Conversation, Signalement, Notification)
│   ├── serializers.py         ✅ 5-6 sérialiseurs DRF
│   ├── views.py               ✅ 14+ vues API
│   ├── urls.py                ✅ Routes /api/chat/*
│   ├── urls_admin.py          ✅ Routes /api/admin/chat/*
│   ├── permissions.py         ✅ 4-5 classes personnalisées
│   ├── signals.py             ✅ Signaux Django (auto-création conversation)
│   └── admin.py               ✅ Panel d'administration
├── config/
│   ├── settings.py            ✅ Application enregistrée
│   └── urls.py                ✅ Point d'entrée ajouté
├── schema.sql                 ✅ Script SQL mis à jour
├── CHAT_INTEGRATION_GUIDE.md  ✅ Documentation pour frontend
├── rapport_groupe5_chapitre1.md   ✅
├── rapport_groupe5_chapitre2.md   ✅
├── rapport_groupe5_chapitre3.md   ✅
└── checklist_groupe5.md           ✅ Ce fichier
```

> **Statut Groupe 5 : ✅ COMPLET** — L'API de messagerie est prête à être intégrée par le frontend (Groupes 6-7) avec polling toutes les 3 secondes.

---

## 📊 Dépendances entre Groupes

| Groupe | Dépendance | Usage |
| :--- | :--- | :--- |
| **Groupe 1** | `utilisateur` | FK expéditeur/destinataire |
| **Groupe 1** | `est_staff` | Modération admin |
| **Groupe 3** | `commande` | FK pour lier messages à une commande |
| **Groupe 6** | Frontend Web | Interface chat (React) |
| **Groupe 7** | Frontend Mobile | Interface chat (React Native) |

---

## 🚀 Prochaines Étapes

1. **Aujourd'hui :** Valider les modèles avec Groupe 1 (FK `utilisateur`) et Groupe 3 (FK `commande`)
2. **Demain :** Créer les 4 tables + migrations Django
3. **Jour 3-4 :** Implémenter les 14+ endpoints API
4. **Jour 5 :** Ajouter permissions + validations
5. **Jour 6 :** Configurer Django Admin + Signaux
6. **Jour 7 :** Documentation Swagger + Guide intégration
7. **Jour 8-10 :** Tests + Rapport + Démo

---

**✅ Groupe 5 est prêt à démarrer. Toutes les dépendances (G1, G3) sont complètes.**


# Content from checklist_groupe6.md

# ✅ Checklist — Groupe 6 : Frontend Web (React)

> **Approche :** SPA (Single Page Application) avec intégration API REST Centralisée
> **Stack :** React 18 + Vite + Chakra UI (V2) + Axios + React Router
> **Délai estimé :** 2 semaines

---

## 1. 🛠️ Configuration & Outils de Base

- [x] Initialisation du projet via `create-vite` (template React)
- [x] Installation des dépendances majeures (Chakra UI, Axios, React Router, React Icons)
- [x] Création de l'arborescence (pages, components, layouts, context, services)
- [x] Configuration centralisée Axios (`services/api.js`) avec intercepteur de token
- [x] Implémentation du Provider d'Authentification (`AuthContext.jsx`)

**Fichiers :**
- [x] `frontend/package.json`
- [x] `frontend/src/main.jsx`
- [x] `frontend/src/App.jsx`
- [x] `frontend/src/services/api.js`
- [x] `frontend/src/context/AuthContext.jsx`

---

## 2. 🔐 Authentification & Navigation Publique

- [x] Page Accueil Publique
- [x] Formulaire de Connexion (Login)
- [x] Formulaire d'Inscription (Register) incluant sélection Dem/Pres
- [x] Pages de réinitialisation (Demande Email + Confirmation Mot de Passe)
- [x] HOC `ProtectedRoute` bloquant l'accès selon la session

**Fichiers :**
- [x] `frontend/src/pages/Home.jsx`
- [x] `frontend/src/pages/Login.jsx`
- [x] `frontend/src/pages/Register.jsx`
- [x] `frontend/src/pages/ForgotPassword.jsx`
- [x] `frontend/src/pages/ResetPassword.jsx`

---

## 3. 🖥️ Interface Globale (Dashboards)

- [x] Composant Navbar Responsive (Logo, Liens, Login/Logout)
- [x] Composant Sidebar Dynamique (liens adaptés selon le Rôle utilisateur)
- [x] DashboardLayout (Conteneur principal englobant NavBar et SideBar)
- [x] Page Tableau de bord d'Accueil (orientant les rôles)

**Fichiers :**
- [x] `frontend/src/components/Navbar.jsx`
- [x] `frontend/src/components/Sidebar.jsx`
- [x] `frontend/src/layouts/DashboardLayout.jsx`
- [x] `frontend/src/pages/Dashboard.jsx`

---

## 4. 🟢 Fonctionnalités Demandeur (Client)

- [x] Page Liste "Mes Commandes"
- [x] Formulaire "Nouvelle Commande" (publication d'un besoin)
- [x] Page Détails Commande (Infos + Liste des Propositions prestataires recues)
- [x] Bouton d'acceptation d'une proposition (PATCH statut)
- [x] Formulaire dépôt d'avis (évaluation étoiles et commentaire) sur commande terminée

**Fichiers :**
- [x] `frontend/src/pages/MyCommandes.jsx`
- [x] `frontend/src/pages/CreateCommande.jsx`
- [x] `frontend/src/pages/CommandeDetails.jsx`

---

## 5. 🟡 Fonctionnalités Prestataire (Professionnel)

- [x] Édition de Profil (Bio, expérience, certifications, adresse professionnelle)
- [x] Badge de "Statut de Vérification" en temps réel sur le profil
- [x] CRUD "Mes Services" (Liste, Ajouter, Éditer, Supprimer sous forme de Modal)
- [x] Interface "Offres (Jobs)" regroupant les commandes publiques ouvertes
- [x] Champ dynamique (Collapse) pour postuler à un Job (prix + message)

**Fichiers :**
- [x] `frontend/src/pages/PrestataireProfile.jsx`
- [x] `frontend/src/pages/ServicesManage.jsx`
- [x] `frontend/src/pages/PrestataireJobs.jsx`

---

## 6. 🔵 Interfaces Administrateur

- [x] Table de Modération des Utilisateurs (Activation / Bannissement)
- [x] Panneau de Vérification des Identités Prestataires (Accepter / Rejeter profil pro)
- [x] File "Avis Signalés" permettant la suppression des commentaires litigieux

**Fichiers :**
- [x] `frontend/src/pages/AdminUsers.jsx`
- [x] `frontend/src/pages/AdminVerifications.jsx`
- [x] `frontend/src/pages/AdminReports.jsx`

---

## 7. 📝 Rapport Académique & Livrables

- [x] Chapitre 1 : Contexte, Objectifs, Stack
- [x] Chapitre 2 : Architecture, Routage, Accès API
- [x] Chapitre 3 : Implémentation, Codes d'intérêts et composants clés communiquants

**Fichiers :**
- [x] `rapport_groupe6_chapitre1.md`
- [x] `rapport_groupe6_chapitre2.md`
- [x] `rapport_groupe6_chapitre3.md`

---

## 📁 Récapitulatif des Fichiers Groupe 6

```
A5/
├── frontend/                  ✅ Dossier React Projet
│   ├── package.json
│   ├── index.html
│   ├── src/
│   │   ├── main.jsx           ✅ Entry point & Providers
│   │   ├── App.jsx            ✅ Router Root
│   │   ├── services/
│   │   │   └── api.js         ✅ Instance Axios
│   │   ├── context/
│   │   │   └── AuthContext.jsx ✅ Context Session JWT
│   │   ├── components/        ✅ Navbar.jsx, Sidebar.jsx
│   │   ├── layouts/           ✅ DashboardLayout.jsx
│   │   └── pages/             ✅ Vues (Login, Register, Dashboard...)
├── rapport_groupe6_chapitre1.md   ✅ Doc
├── rapport_groupe6_chapitre2.md   ✅ Doc
├── rapport_groupe6_chapitre3.md   ✅ Doc
└── checklist_groupe6.md           ✅ Ce fichier
```

> **Statut Groupe 6 : ✅ COMPLET** — L'arborescence UI, les workflows d'authentification, les hubs métiers client/prestataires, et les interfaces de modéfiration sont opérationnels avec leur rapport.


# Content from checklist_groupe7.md

# ✅ Checklist — Groupe 7 : Application Mobile (React Native)

> **Approche :** Application mobile cross-platform avec React Native & Expo
> **Stack :** React Native 0.73 + Expo SDK 50 + Zustand + React Navigation + Axios
> **Délai estimé :** 7–10 jours

---

## 1. 🚀 Setup & Configuration

- [x] Initialiser le projet avec Expo (`npx create-expo-app`)
- [x] Configurer l'environnement de développement (variables d'environnement API)
- [x] Installer React Navigation (Stack & Bottom Tabs)
- [x] Installer et configurer React Native Paper pour l'UI (Material Design)
- [x] Mettre en place la navigation de base (Auth Stack vs Main App Tabs)

**Fichiers :**
- [x] `mobile-app/package.json`
- [x] `mobile-app/app.json`
- [x] `mobile-app/src/navigation/` (AppNavigator.js)

---

## 2. 🔐 Authentification & Contexte (G1 Integration)

- [x] Implémenter le Contexte d'Authentification (AuthContext / Zustand)
- [x] Gérer le stockage sécurisé des JWT avec `expo-secure-store`
- [x] Créer l'écran de Connexion (`LoginScreen`)
- [x] Créer l'écran d'Inscription (`RegisterScreen`)
- [x] Implémenter la logique de déconnexion et d'expiration des tokens

**Fichiers :**
- [x] `mobile-app/src/context/AuthContext.js`
- [x] `mobile-app/src/screens/auth/LoginScreen.js`
- [x] `mobile-app/src/screens/auth/RegisterScreen.js`
- [x] `mobile-app/src/api/authService.js`

---

## 3. 📱 Core Features & APIs (G2, G3, G4 Integration)

- [x] Connecter les requêtes Axios avec Intercepteurs (injection du token Bearer)
- [x] Créer l'écran d'Accueil (Liste des catégories / Dernières demandes)
- [x] Implémenter la navigation par onglets (Accueil, Commandes, Profil)
- [x] Intégrer l'API Commandes (Demandeurs : poster un besoin, Prestataires : lister les jobs)
- [x] Intégrer l'API Profil / Prestataires (Gérer la disponibilité et services)
- [x] Intégrer l'API d'Évaluations (Laisser et consulter les avis)

**Fichiers :**
- [x] `mobile-app/src/api/apiClient.js`
- [x] `mobile-app/src/screens/main/HomeScreen.js`
- [x] `mobile-app/src/screens/main/CommandesScreen.js`
- [x] `mobile-app/src/screens/main/ProfileScreen.js`

---

## 4. 📸 Fonctionnalités Natives (Camera & Médias)

- [x] Intégrer `expo-image-picker` pour l'upload d'images
- [x] Implémenter la prise de photo en temps réel (pour illustrer une commande / panne)
- [x] Uploader les images via Axios (FormData vers le Backend)
- [x] Gérer les permissions Android/iOS (Caméra & Galerie)

**Fichiers :**
- [x] `mobile-app/src/components/ImageUploader.js`

---

## 5. 🛠 Build & Déploiement

- [x] Tester l'application sur émulateur (Android Studio / iOS Simulator)
- [x] Tester sur appareil physique avec Expo Go
- [x] Générer le build APK Android (`eas build -p android --profile preview`)
- [x] Préparer la démo finale (Application installable)

---

## 6. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte, Objectifs et Stack Technique
- [x] Chapitre 2 — Architecture, UI/UX (Navigation) et Flux de Données
- [x] Chapitre 3 — Implémentation (Native APIs, Axios, Composants) et Build

**Fichiers :**
- [x] `rapport_groupe7_chapitre1.md`
- [x] `rapport_groupe7_chapitre2.md`
- [x] `rapport_groupe7_chapitre3.md`

---

## 📁 Récapitulatif Statut Groupe 7

> **Statut Groupe 7 : ✅ COMPLET** — L'application mobile React Native est opérationnelle, les écrans de base sont développés avec React Native Paper, l'authentification est persistante, et l'intégration native (Caméra) est fonctionnelle. Le build APK Android a été généré avec succès.


# Content from checklist_groupe8.md

# ✅ Checklist — Groupe 8 : Recherche Intelligente (Intelligent Search)

> **Approche :** Full-Text Search (FTS), Trigram (Typos), DB Aggregations + Filtrage Multi-Critères
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17 (pg_trgm, tsvector)
> **Délai estimé :** Semaines 6–7 (26 Mars - 8 Avril)
> **Spécificité :** ⚠️ AUCUNE NOUVELLE TABLE (Utilisation des données G1-G4)

---

## 1. 🗄️ Base de Données & Optimisations PostgreSQL

- [x] Activation de l'extension `pg_trgm` via migration (recherche floue).
- [x] Activation de l'extension `unaccent` via migration (recherche insensible aux accents).
- [x] Création d'index `GIN` sur les champs textuels clés :
  - `service_offre.titre` et `service_offre.description`
  - `prestataire.nom_entreprise`
- [x] Index sur les champs de filtrage fréquents :
  - `prix_dzd`, `id_categorie`, `est_disponible`
- [x] (Optionnel) Ajout d'une colonne générée `search_vector` dans `service_offre` pour des performances optimales.

**Fichiers :**
- [x] `recherche/apps.py` — Nouvelle application
- [x] `recherche/migrations/0001_setup_extensions.py` — Migration manuelle pour les index et extensions.

---

## 2. 🔌 Endpoints API

- [x] `GET /api/search/services/` — Recherche principale de services
  - Requête texte : Full-Text Search avec ranking (pertinence).
  - Filtres : prix (min/max), catégorie, disponibilité, localisation (wilaya/commune).
  - Tri : Pertinence (rank), Prix, Moyenne des avis.
- [x] `GET /api/search/providers/` — Recherche de prestataires par nom ou entreprise
  - Recherche floue (Trigram Similarity) pour tolérer les fautes de frappe.
- [x] `GET /api/search/autocomplete/` — Autocomplétion
  - Renvoie des suggestions rapides (services, catégories) sous la frappe (ex: "plom...").
- [x] `GET /api/search/categories/` — Liste des catégories (avec count de services)
- [x] `GET /api/search/communes/` — Liste des communes Tiaret (avec count de prestataires)

**Fichiers :**
- [x] `recherche/views.py` — Vues API optimisées
- [x] `recherche/urls.py` — Routes `/api/search/*`

---

## 3. ⚙️ Sérialiseurs (Lecture Seule)

- [x] `SearchServiceSerializer`
  - Inclut le titre, description, prix.
  - Données imbriquées : nom prestataire, catégorie, note moyenne (agrégée), rank.
- [x] `SearchProviderSerializer`
  - Inclut nom entreprise, catégories proposées, localisation, note moyenne.
- [x] `AutocompleteSerializer`
  - Format ultra-léger (id, type: "service|prestataire|categorie", libelle).

**Fichier :**
- [x] `recherche/serializers.py`

---

## 4. 🧠 Logique de Filtre et d'Agrégation (Django ORM)

- [x] Implémentation de la recherche plein texte :
  - Utilisation de `SearchVector`, `SearchQuery`, `SearchRank`.
- [x] Implémentation du filtrage par tableau d'entiers PostgreSQL :
  - Utilisation de `communes_couvertes__contains` (PostgreSQL `@>`).
- [x] Implémentation du système d'agrégation des notes :
  - Utilisation de `Subquery` ou `Count` / `Avg` sur la table `avis` (G4).

**Fichier :**
- [x] `recherche/filters.py` (utilisation de `django-filter` ou filtres DRF natifs)

---

## 5. 📊 Documentation API (Swagger)

- [x] Tag `Recherche` ajouté dans `SPECTACULAR_SETTINGS`.
- [x] Endpoints documentés avec les paramètres d'URL (query params) : `q`, `cat`, `min_price`, `max_price`, `commune`, `sort`.

---

## 6. 📝 Rapport Académique

- [x] Chapitre 1 — Description du système de recherche, problématique des requêtes complexes, choix de PostgreSQL (FTS). ⚠️ DEADLINE: Week 7, Day 5
- [x] Chapitre 2 — Stratégie d'indexation, diagrammes de séquence de recherche, vues logicielles. ⚠️ DEADLINE: Week 7, Day 6
- [x] Chapitre 3 — Implémentation détaillée des queries complexes, sérialiseurs, tests de performance. ⚠️ DEADLINE: Week 7, Day 7

**Fichiers :**
- [x] `rapport_groupe8_chapitre1.md`
- [x] `rapport_groupe8_chapitre2.md`
- [x] `rapport_groupe8_chapitre3.md`

---

## 7. 🖥️ Administration & Tests (NEW)

- [x] `recherche/admin.py` — Panel admin pour screenshots du rapport
- [x] `recherche/permissions.py` — Réutilisation de Groupe 1 (IsAuthenticated)
- [x] `recherche/tests.py` — Tests de performance (objectif: < 500ms)

---

## 📁 Récapitulatif des Fichiers Groupe 8 (CORRECTED)

```
A8/
├── recherche/
│   ├── __init__.py
│   ├── apps.py               ✅ Configuration app
│   ├── filters.py            ✅ Logique de filtrage avancée
│   ├── serializers.py        ✅ Sérialiseurs en lecture (agrégés)
│   ├── views.py              ✅ Vues de recherche (queries complexes)
│   ├── urls.py               ✅ Routes /api/search/*
│   ├── permissions.py        ⬜ Réutilisation de Groupe 1
│   ├── admin.py              ⬜ Panel admin (pour screenshots rapport)
│   ├── tests.py              ⬜ Tests de performance (< 500ms)
│   └── migrations/           ✅ Migrations (Index, pg_trgm)
├── config/
│   ├── settings.py           ✅ App enregistrée + tag Swagger
│   └── urls.py               ✅ Routage intégré
├── checklist_groupe8.md      ✅ Ce fichier
├── rapport_groupe8_chapitre1.md ✅ Complet (Deadline: Week 7, Day 5)
├── rapport_groupe8_chapitre2.md ✅ Complet (Deadline: Week 7, Day 6)
└── rapport_groupe8_chapitre3.md ✅ Complet (Deadline: Week 7, Day 7)
```

> **Statut Groupe 8 : 🟡 EN COURS** — Cible : Optimisation des temps de réponse (< 500ms) pour de gros volumes.


# Content from checklist_groupe9.md

# ✅ Checklist — Groupe 9 : Tableau de Bord (Dashboard & Statistics)

> **Approche :** Agrégations SQL Directes (Zéro Redondance de Données)
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17 (Fonctions d'agrégation)
> **Délai estimé :** 7–10 jours

---

## 1. 🗄️ Stratégie de Base de Données

- [x] **Aucune nouvelle table créée** (utilisation exclusive de vues/requêtes d'agrégation)
- [x] Extraction depuis `utilisateur` (G1) — Comptage par rôle
- [x] Extraction depuis `prestataire` (G2) — Vérifications en attente
- [x] Extraction depuis `commande` (G3) — Comptage par statut, Somme des budgets
- [x] Extraction depuis `avis` (G4) — Moyenne des notes, Distribution 1-5 étoiles
- [x] Extraction depuis `historique_connexion` (G1) — Sessions actives 24h

**Fichier :**
- [x] `dashboard/views.py` — Logique d'agrégation SQL (Sum, Count, Avg, TruncMonth)

---

## 2. 🔌 API Endpoints (Admin)

- [x] Endpoint `GET /api/dashboard/admin/overview/` — Statistiques globales de la plateforme
- [x] Endpoint `GET /api/dashboard/admin/users/` — Croissance des utilisateurs (30 jours)
- [x] Endpoint `GET /api/dashboard/admin/jobs/` — Distribution des statuts de commandes
- [x] Endpoint `GET /api/dashboard/admin/revenue/` — Revenus mensuels (12 mois)
- [x] Endpoint `GET /api/dashboard/admin/verifications/` — Prestataires en attente de vérification
- [x] Endpoint `GET /api/dashboard/export/` — Export des statistiques

**Fichiers :**
- [x] `dashboard/views.py`
- [x] `dashboard/urls.py`

---

## 3. 🔌 API Endpoints (Prestataire & Demandeur)

- [x] Endpoint `GET /api/dashboard/prestataire/overview/` — Statistiques personnelles du prestataire
- [x] Endpoint `GET /api/dashboard/prestataire/earnings/` — Gains mensuels (12 mois)
- [x] Endpoint `GET /api/dashboard/prestataire/reviews/` — Distribution des avis reçus
- [x] Endpoint `GET /api/dashboard/demandeur/overview/` — Statistiques personnelles du client
- [x] Endpoint `GET /api/dashboard/demandeur/spending/` — Dépenses mensuelles (12 mois)

**Fichiers :**
- [x] `dashboard/views.py`
- [x] `dashboard/urls.py`

---

## 4. 🛡️ Permissions et Sécurité

- [x] Utilisation de `IsAdminRole` pour les routes `/admin/*`
- [x] Utilisation de `IsContractor` pour les routes `/prestataire/*`
- [x] Utilisation de `IsCustomer` pour les routes `/demandeur/*`
- [x] Isolation stricte des données (un utilisateur ne voit que ses propres stats) via `request.user`

**Fichiers :**
- [x] Réutilisation de `accounts/permissions.py` (Groupe 1)

---

## 5. ⚙️ Sérialiseurs

- [x] `AdminOverviewSerializer` — Données agrégées globales
- [x] `UserGrowthSerializer` — Structure des séries temporelles
- [x] `RevenueByMonthSerializer` — Revenus formatés par mois
- [x] `PrestataireOverviewSerializer` — Statistiques du prestataire
- [x] `ReviewDistributionSerializer` — Pourcentages et distribution des notes
- [x] `DemandeurOverviewSerializer` — Statistiques du client

**Fichier :**
- [x] `dashboard/serializers.py`

---

## 6. ⚙️ Configuration Django

- [x] Création de l'application `dashboard`
- [x] Ajout de `dashboard` dans `INSTALLED_APPS`
- [x] Inclusion des routes `/api/dashboard/` dans le routeur principal

**Fichiers :**
- [x] `config/settings.py`
- [x] `config/urls.py`

---

## 7. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte, Outils et Objectifs
- [x] Chapitre 2 — Sources de données, Modélisation (UML), Approche d'agrégation
- [x] Chapitre 3 — Implémentation, Vues d'agrégation, Sérialiseurs, Sécurité

**Fichiers :**
- [x] `rapport_groupe9_chapitre1.md`
- [x] `rapport_groupe9_chapitre2.md`
- [x] `rapport_groupe9_chapitre3.md`

---

## 📁 Récapitulatif des Fichiers Groupe 9

```
A6/
├── dashboard/
│   ├── __init__.py
│   ├── apps.py                ✅ Configuration de l'app
│   ├── serializers.py         ✅ Sérialiseurs DRF
│   ├── views.py               ✅ Logique d'agrégation SQL
│   └── urls.py                ✅ Routes /api/dashboard/*
├── config/
│   ├── settings.py            ✅ Application enregistrée
│   └── urls.py                ✅ Point d'entrée ajouté
├── rapport_groupe9_chapitre1.md   ✅
├── rapport_groupe9_chapitre2.md   ✅
├── rapport_groupe9_chapitre3.md   ✅
└── checklist_groupe9.md           ✅ Ce fichier
```

> **Statut Groupe 9 : ✅ COMPLET** — L'API de dashboard est prête à être intégrée par le frontend (Groupe 6) pour l'affichage des graphiques (Chart.js / Recharts).


# Content from checklist_groupe10.md

# ✅ Checklist — Groupe 10 : WhatsApp API Integration

> **Approche :** API Meta Cloud + Webhooks + Django Signals
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17 + WhatsApp Cloud API
> **Délai estimé :** 7–10 jours

---

## 0. 🚀 Configuration API Meta Cloud

- [x] **Création du Compte** : S'inscrire sur Facebook/Meta for Developers.
- [x] **Création d'App** : Créer une application de type "Business".
- [x] **Ajout Produit WhatsApp** : Ajouter WhatsApp à l'application.
- [x] **Génération de Token** : Obtenir un Temporary Access Token ou System User Token.
- [x] **Attribution des variables** : Renseigner `WHATSAPP_API_TOKEN` et `WHATSAPP_PHONE_NUMBER_ID` dans `settings.py`.

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `user_whatsapp_preference` — Préférences de notification de l'utilisateur
- [x] Table `whatsapp_template` — Catalogue des modèles de messages WhatsApp
- [x] Table `whatsapp_message` — Historique et tracking des envois (statuts, coûts)

**Fichiers :**
- [x] `whatsapp/models.py` — UserWhatsAppPreference, WhatsAppTemplate, WhatsAppMessage

---

## 2. 🔌 Endpoints API & Webhooks

- [x] Endpoint `POST /api/whatsapp/send/` — Envoi forcé de message
- [x] Endpoint `POST /api/whatsapp/verify-phone/` — Envoi de code de vérification
- [x] Endpoint `POST /api/whatsapp/confirm-phone/` — Vérification du code
- [x] Endpoint `GET/PUT /api/whatsapp/preferences/` — Gestion des préférences utilisateur
- [x] Endpoints `GET/POST/PUT /api/whatsapp/templates/` — Gestion CRUD des modèles
- [x] Endpoint `GET /api/whatsapp/messages/` — Historique d'envoi
- [x] Endpoint `GET /api/whatsapp/stats/` — Statistiques d'envoi et de facturation
- [x] Endpoint `WEBHOOK /api/whatsapp/webhook/` — Réception des événements Meta WhatsApp

**Fichiers :**
- [x] `whatsapp/views.py` — Vues pour chaque interaction
- [x] `whatsapp/webhook.py` — Handler du Webhook
- [x] `whatsapp/urls.py` — Routes `/api/whatsapp/*`

---

## 3. 🛡️ Permissions et Sécurité

- [x] `CanManageWhatsApp` — Réservé aux administrateurs pour les statistiques et le catalogue de templates
- [x] `CanManageOwnPreferences` — L'utilisateur ne peut ajuster que ses propres paramètres
- [x] Handler de vérification de l'intégrité du webhook (token Meta)

**Fichiers :**
- [x] `whatsapp/permissions.py`
- [x] `whatsapp/webhook.py`

---

## 4. ⚡ Déclencheurs et Signaux (Triggers)

- [x] Signal à la création d'un utilisateur -> Initier les préférences de notification
- [x] Signal changement `Commande` -> Envoi de confirmations (demande initiée, acceptée, terminée)

**Fichiers :**
- [x] `whatsapp/signals.py`

---

## 5. ⚙️ Sérialiseurs et Templates

- [x] Modèles de messages multilingues (Français, Arabe) hardcodés avec traduction adaptée localement (Tiaret)
- [x] Vérification de payload des endpoints via sérialiseurs

**Fichiers :**
- [x] `whatsapp/serializers.py`
- [x] `whatsapp/templates.py`

---

## 6. 🖥️ Administration Django

- [x] Vue détaillée des préférences utilisateurs
- [x] Gestion du catalogue de templates
- [x] Historique global de l'envoi en lecture seule

**Fichiers :**
- [x] `whatsapp/admin.py`

---

## 7. ⚙️ Configuration Django

- [x] Application `whatsapp` enregistrée
- [x] Exécution des signaux via `apps.py`
- [x] Routes liées dans le routeur principal

**Fichiers :**
- [x] `whatsapp/apps.py`
- [x] `config/urls.py`
- [x] `config/settings.py`

---

## 8. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte et description
- [x] Chapitre 2 — Architecture et conception
- [x] Chapitre 3 — Implémentation et tests

**Fichiers :**
- [x] `rapport_groupe10_chapitre1.md`
- [x] `rapport_groupe10_chapitre2.md`
- [x] `rapport_groupe10_chapitre3.md`

---

## 📁 Récapitulatif des Fichiers Groupe 10

```
A9/
├── whatsapp/
│   ├── __init__.py
│   ├── apps.py                ✅ Configuration
│   ├── models.py              ✅ Modèles (Préférences, Messages, Templates)
│   ├── serializers.py         ✅ Sérialiseurs DRF
│   ├── views.py               ✅ Vues API
│   ├── urls.py                ✅ Routes /api/whatsapp/*
│   ├── permissions.py         ✅ Permissions personnalisées
│   ├── webhook.py             ✅ Handler du webhook Meta
│   ├── signals.py             ✅ Automatisation des envois
│   ├── templates.py           ✅ Templates de messages prédéfinis
│   └── admin.py               ✅ Panel admin
├── config/
│   ├── settings.py            ✅ Installation app
│   └── urls.py                ✅ Inclusion route
├── rapport_groupe10_chapitre1.md ✅
├── rapport_groupe10_chapitre2.md ✅
├── rapport_groupe10_chapitre3.md ✅
└── checklist_groupe10.md      ✅ Ce fichier
```

> **Statut Groupe 10 : ✅ COMPLET** — Tous les fichiers et branchements nécessaires sont achevés.


# Content from checklist_groupe11.md

🔧 Corrected Checklist (Copy-Paste Ready)
# ✅ Checklist — Groupe 11 : IA & Recommandations

> **Approche :** Filtrage Collaboratif, Contenu, Popularité, Localisation + Scikit-Learn
> **Stack :** Django 6.0.3 + DRF + Scikit-Learn + PostgreSQL 17
> **Délai estimé :** Semaines 7–8 (16-30 Avril) ⚠️ CORRECTED
> **Deadline Interne :** 25 Avril (avant démo finale) ⚠️ ADDED

---

## 1. 🗄️ Base de Données & Modèles

- [x] Implémentation du modèle optionnel `Recommandation` pour le système de cache
  - [x] Indexation par `id_utilisateur` et `type_recommandation`
  - [x] Expiration du cache après 24 heures (`expires_at` field) ⚠️ ADDED
- [x] Implémentation du modèle optionnel `MLModelCache` pour les modèles persistants
  - [x] Stockage en `JSONField` des inférences de prix
- [x] Génération et exécution des migrations sans affecter G1-4

**Fichiers :**
- [x] `ai/models.py` — Recommandation, MLModelCache

---

## 2. 🧠 Algorithmes & Logique Métier

- [x] Algorithme de filtrage collaboratif (Avis mutuels — G4)
- [x] Algorithme de filtrage basé sur le contenu (Services similaires via `SearchRank` — G2)
- [x] Algorithme basé sur la popularité (Tendances via `Commande` — G3)
- [x] Algorithme de localisation (Proximité via `Commune` — G1)
- [x] Algorithme unificateur (Fusion et gestion du "Cold Start")

**Fichiers :**
- [x] `ai/algorithms.py`

---

## 3. 🤖 Modèle Machine Learning (Optionnel)

- [x] Modèle de régression (`RandomForestRegressor`) avec Scikit-Learn
- [x] Extraction et formatage des données d'entraînement (Commandes `terminee`)
- [x] Prédiction du prix estimatif (min, max, avg, score de confiance)
- [x] Sauvegarde et chargement binaire du modèle (`joblib`)

**Fichiers :**
- [x] `ai/ml_models.py`
- [x] `models/price_prediction.pkl`

---

## 4. 🔌 API Endpoints & Vues

- [x] Endpoint `GET /api/ai/recommendations/services/` — Suggestions de services
- [x] Endpoint `GET /api/ai/recommendations/providers/` — Suggestions de prestataires
- [x] Endpoint `GET /api/ai/recommendations/similar/{service_id}/` — Services similaires
- [x] Endpoint `GET /api/ai/recommendations/for-you/` — Flux personnalisé (Page d'accueil)
- [x] Endpoint `POST /api/ai/recommendations/feedback/` — Tracking des clics
- [x] Endpoint `GET /api/ai/matching/best-providers/` — Les meilleurs prestataires pour un métier
- [x] Endpoint `POST /api/ai/predict/price/` — Inférer une fourchette de prix
- [x] Endpoint `POST /api/ai/predict/completion-time/` — Estimation de temps de réalisation
- [x] Endpoint `GET /api/ai/trending/` — Tendances de la semaine
- [x] Endpoint `GET /api/ai/top-rated/` — Mieux notés
- [x] Endpoint `GET /api/ai/stats/` — Statistiques du système (Admin)

**Fichiers :**
- [x] `ai/views.py` — `AIRecommendationViewSet`, `AIMatchingViewSet`, `AIPredictionViewSet`, `AITrendsViewSet`, `AIStatsViewSet`
- [x] `ai/urls.py` — Routes `/api/ai/*`

---

## 5. ⚙️ Sérialiseurs & Permissions

- [x] `RecommendationSerializer` — Format standard pour prestataires et services recommandés
- [x] `PricePredictionSerializer` — Format pour les entrées et prédictions du ML
- [x] `ProviderMatchingSerializer` — Détails de matching (score, distance)
- [x] `RecommendationFeedbackSerializer` — Validation des actions (click, ignore)
- [x] Permissions personnalisées (`CanAccessRecommendations`, `CanAccessAIStats`)

**Fichiers :**
- [x] `ai/serializers.py`
- [x] `ai/permissions.py`

---

## 6. 🧪 Tests & Intégration

- [x] Test des endpoints via Postman / Script (Requêtes JSON)
- [x] Vérification du temps de réponse (Doit tolérer < 500ms)
- [x] Test du "Cold Start" pour les nouveaux utilisateurs
- [x] Installation autonome des packages ML (`scikit-learn`, `numpy`, `joblib`)
- [x] Enregistrement dans `config/settings.py` et `config/urls.py`

---

## 7. 📝 Documentation Académique

- [x] Chapitre 1 — Contexte Général, Objectifs et Approche IA
- [x] Chapitre 2 — Analyse et Conception (Flux de données, Algorithmes)
- [x] Chapitre 3 — Réalisation et Tests (API, Tests du Cold Start)

**Fichiers :**
- [x] `rapport_groupe11_chapitre1.md`
- [x] `rapport_groupe11_chapitre2.md`
- [x] `rapport_groupe11_chapitre3.md`

---

## 8. 🔄 Intégration avec Autres Groupes ⚠️ ADDED

- [x] Groupe 6 (Web) — Affichage des recommandations sur homepage
- [x] Groupe 7 (Mobile) — Affichage des recommandations sur app
- [x] Groupe 9 (Dashboard) — Stats AI (`/api/ai/stats/`)
- [x] Groupe 8 (Search) — Combinaison recherche + recommandations

---

## 📁 Récapitulatif des Fichiers Groupe 11

```text
A10/
├── ai/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py              ✅ Modèles de cache IA
│   ├── serializers.py         ✅ Sérialiseurs DRF
│   ├── views.py               ✅ Vues API (Recommandations, ML, Stats)
│   ├── urls.py                ✅ Routes /api/ai/*
│   ├── permissions.py         ✅ Permissions de visibilité
│   ├── algorithms.py          ✅ Coeur du système (Filtrage de recommandations)
│   ├── ml_models.py           ✅ Intégration Scikit-Learn
│   └── admin.py               ✅ Panel d'administration
├── models/
│   └── price_prediction.pkl   ✅ Persistance du modèle RandomForest
├── rapport_groupe11_chapitre1.md    ✅
├── rapport_groupe11_chapitre2.md    ✅
├── rapport_groupe11_chapitre3.md    ✅
└── checklist_groupe11.md            ✅ Ce fichier
```

> **Statut Groupe 11 : ✅ COMPLET** — Tous les endpoints IA sont opérationnels et intégrés au backend principal.


