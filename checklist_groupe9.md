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
