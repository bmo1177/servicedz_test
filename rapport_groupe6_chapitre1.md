# Chapitre 1 : Contexte et Étude Préalable (Groupe 6 - Frontend Web)

## 1.1 Introduction
Le développement d'une plateforme intelligente permettant la mise en relation entre des demandeurs et des prestataires locaux constitue l'objectif principal de ce projet d'envergure. Dans le cadre de cette architecture, le **Groupe 6** est responsable de la conception et du développement de l'interface client (Frontend Web). Ce chapitre introduit le cadre du projet, les objectifs du module frontend, ainsi que les choix technologiques adoptés pour répondre aux exigences fonctionnelles et non-fonctionnelles.

## 1.2 Objectif du Module Frontend Web
Le Frontend Web joue un rôle critique puisqu'il est le point de contact direct entre la plateforme et ses trois types d'utilisateurs principaux : le **Demandeur** (Client), le **Prestataire** (Professionnel), et l'**Administrateur**.
Les principaux objectifs assignés au Groupe 6 sont :
1.  **Expérience Utilisateur (UX) Intuitive :** Offrir une navigation fluide, accessible et réactive.
2.  **Intégration API :** Communiquer efficacement avec le backend (Groupes 1 à 4) via une architecture REST.
3.  **Sécurité et Gestion des Sessions :** Gérer l'authentification basée sur JWT et protéger les routes selon le rôle de l'utilisateur.
4.  **Modularité :** Concevoir une interface basée sur des composants réutilisables.

## 1.3 Choix Technologiques
Le choix de la pile technologique (stack) a été orienté vers la performance, la standardisation, et la rapidité de développement. Les technologies suivantes ont été retenues :

*   **React 18 :** Bibliothèque JavaScript de référence pour la création d'interfaces utilisateurs interactives et réactives.
*   **Vite :** Outil de build moderne offrant des temps de démarrage extrêmement rapides (HMR) par rapport aux bundlers classiques (comme Webpack).
*   **Chakra UI (v2) :** Bibliothèque de composants UI modulaire et accessible fournissant des éléments visuels prêts à l'emploi tels que des boutons, formulaires, et grilles responsives.
*   **React Router DOM (v6) :** Système de routage standard pour les applications React (Single Page Applications - SPA).
*   **Axios :** Client HTTP basé sur les Promesses pour effectuer des requêtes vers le Backend Django REST Framework (DRF), incluant la gestion des intercepteurs pour les tokens JWT.
*   **React Context API & Zustand :** Outils de gestion d'état centralisée pour encapsuler l'état global, spécifiquement l'authentification et les préférences de session.
*   **Structure de Code :** L'utilisation de React Hooks (et du paradigme fonctionnel) permet un code plus clair et modulable tout au long du cycle de vie des composants.

## 1.4 Exigences Évaluées
*   **Fonctionnelles :** Permettre l'inscription, la connexion, la soumission de requêtes, la gestion de profil, et la modération administrative centralisée.
*   **Non-Fonctionnelles :** L'interface doit être totalement "Responsive" (adaptable sur PC, tablettes et smartphones) afin de préparer un terrain solide (Group 7) ou d'agir en tant qu'alternative mobile via le navigateur.

## 1.5 Conclusion
La définition de ces standards et le choix de cette stack assurent une base pérenne. Le chapitre suivant détaillera l'architecture conceptuelle des interfaces, la hiérarchie des composants, et la gestion du routage.
