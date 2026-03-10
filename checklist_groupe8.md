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
