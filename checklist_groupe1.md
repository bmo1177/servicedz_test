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
