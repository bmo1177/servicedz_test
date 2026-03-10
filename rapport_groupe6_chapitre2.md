# Chapitre 2 : Architecture du Frontend (Groupe 6)

## 2.1 Introduction
La robustesse d'une application React de moyenne/grande envergure réside dans sa structuration. Ce chapitre décrit l'architecture des composants de la SPA (Single Page Application), le routage selon le rôle d'utilisateur (RBAC Frontend), ainsi que la gestion intelligente des communications asynchrones.

## 2.2 Arborescence du Projet
L'architecture de fichiers privilégiée au sein du dossier `src/` sépare rigoureusement la logique métier, la présentation et les configurations.

```text
src/
├── components/   # Composants UI partagés ou réutilisables (Navbar, Sidebar, Modals)
├── context/      # Gestion de l'état global et contexte (ex: AuthContext)
├── layouts/      # Templates de structuration de page (DashboardLayout)
├── pages/        # Vues principales routées correspondant aux pages du site
├── services/     # Fichiers d'intégration avec les APIs externes (Axios instance)
├── App.jsx       # Composant racine définissant le routage (React Router)
└── main.jsx      # Point d'entrée de l'application (Injection du Provider Chakra)
```

## 2.3 Approche du Routage et de la Sécurité (HOC)
Le système de navigation repose sur **React Router DOM**. Le contrôle d'accès aux pages sensibles est garanti par l'utilisation de composants d'ordre supérieur (HOC), en particulier le `ProtectedRoute`.

*   **ProtectedRoute :** Encapsule les tracés de type `/dashboard/*`. Il interroge d'`AuthContext` pour vérifier la présence d'un token valide. S'il n'est pas détecté, une redirection automatique (via `<Navigate>`) s'opère vers la page `/login`.
*   **Nested Routes :** Le Layout principal (DashboardLayout) a été combiné aux Nested Routes dans `Dashboard.jsx`. Cela permet de ne redessiner que le corps de la page lors de la navigation entre les fonctionnalités (ex. passer de "Menu Commandes" à "Menu Profil") tout en conservant la Navbar et la Sidebar constantes.

## 2.4 Architecture des Vues par Acteur
Le développement de l'interface répond spécifiquement aux besoins des profils impliqués :

1.  **Invité (Public) :** Navigation sur la Home (Page vitrine), pages de création de comptes (Register) et connexion (Login/Mot de passe oublié).
2.  **Client (Demandeur) :**
    *   **Dashboard :** Liste des commandes déposées (`MyCommandes`).
    *   **Page de saisie :** Formulaires pour proposer de nouvelles offres d'emplois.
    *   **Page de Détails :** Acceptation des propositions des prestataires, accès aux factures, rédaction des avis.
3.  **Professionnel (Prestataire) :**
    *   **Gestion des Services :** Interface modale CRUD pour ajouter, éditer et supprimer des expertises proposées.
    *   **Plateforme de Bid (Jobs) :** Visualisation des jobs clients publics, interface de soumission de tarifs (Propositions).
    *   **Espace Profil :** Ajustement des informations professionnelles et statut de certification.
4.  **Administrateur :**
    *   Interface lourde type "Data Table" permettant l'activation/bannissement des utilisateurs (Groupe 1).
    *   Modération des signalements sous forme de table (Action: Ignorer, Supprimer).
    *   File d'attente d'approbation d'identité de Prestataires (Groupe 2).

## 2.5 L'Instance API Centralisée
Au cœur de l'architecture réside `api.js` (basé sur Axios). Cette instance globale simplifie le développement de chaque "Page".
*   Gère le préfixe URL : `http://localhost:8000/api/`.
*   **Intercepteur Requête :** Injecte automatiquement l'entête HTTP `Authorization: Bearer <token>` dans chaque appel, protégeant ainsi chaque action.
*   **Intercepteur Réponse :** Possibilité d'intercepter les statuts 401 (Unauthorized) afin d'invoquer une deconnexion et forcer le rafraichissement du JWT.

## 2.6 Conclusion
L'architecture de l'application Frontend propose un modèle découplé. Elle assure la liaison transparente entre l'expérience visuelle utilisateur et la logique fonctionnelle du Backend, tout en maximisant la scalabilité pour l'import final.
