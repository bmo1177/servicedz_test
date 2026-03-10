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
