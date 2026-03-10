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
