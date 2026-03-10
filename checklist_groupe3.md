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
