# Chapitre 1 : Introduction et Contexte — Module Avis & Feedback

## 1.1 Introduction

Dans le cadre du développement de la **Smart Local Platform for Service Providers (Tiaret)**, le module de gestion des avis et des retours d'expérience (Module 4) joue un rôle central dans l'établissement d'un climat de confiance entre les demandeurs et les professionnels.

Une fois qu'une prestation de service est finalisée et que son statut passe à *« terminée »*, il est crucial d'offrir au client la possibilité d'évaluer la qualité du travail effectué. Ce système de notation (de 1 à 5 étoiles) et de commentaires permet de :
1. **Valoriser les bons prestataires** en augmentant leur visibilité et leur réputation sur la plateforme.
2. **Informer les futurs clients** grâce aux retours d'expérience authentiques.
3. **Assurer un contrôle qualité** continu des services proposés au sein de la wilaya de Tiaret.

## 1.2 Objectifs du Module (Groupe 4)

L'implémentation de ce module répond à plusieurs objectifs fonctionnels spécifiques :

- **Évaluation post-prestation :** Permettre aux demandeurs de noter et de commenter un prestataire de manière unique (un seul avis par commande finalisée).
- **Droit de réponse :** Offrir aux prestataires la possibilité de répondre publiquement aux avis laissés par leurs clients.
- **Modération et sécurité :** Intégrer un système de signalement (flagging) permettant à tout utilisateur de reporter un avis inapproprié (spam, insulte, faux avis), avec un traitement par les administrateurs.
- **Agrégation des performances :** Calculer et mettre en cache les statistiques globales de chaque prestataire (note moyenne, répartition des notes, nombre total d'avis) pour une intégration rapide dans les résultats de recherche.
- **Intégrité temporelle :** Restreindre la fenêtre de modification d'un avis à une durée déterminée (ex. 7 jours) pour éviter les manipulations abusives à long terme.

## 1.3 Intégration avec les autres groupes

Le module indépendant du Groupe 4 repose sur des interactions strictes avec les autres composants du système :

| Dépendance | Interactions requises |
| :--- | :--- |
| **Groupe 1 (Authentification)** | Utilisation du modèle `Utilisateur` étendu et des rôles sécurisés (`IsCustomer`, `IsContractor`, `IsAdminRole`) pour limiter l'accès. |
| **Groupe 2 (Prestataires)** | Rattachement des avis, réponses et statistiques agrégées au modèle `Prestataire`. |
| **Groupe 3 (Commandes)** | Conditionnement *sine qua non* de la création d'un avis à l'état `statut == 'terminee'` du modèle `Commande`. |

## 1.4 Choix Technologiques

Bien que le projet global utilise une stack standardisée, ce module exploite particulièrement :

- **Django ORM Constraints :** Utilisation de `CheckConstraint` (vérification de la plage de notes entre 1 et 5) et `unique_together` (garantie d'un seul avis par commande).
- **PostgreSQL Aggregation :** L'endpoint des statistiques utilise des fonctions d'agrégation SQL natives via l'ORM (`Avg`, `Count`) pour générer les rapports de performance en temps réel sans latence.
- **DRF Custom Permissions :** Développement de permissions sur mesure (`IsReviewOwner`, `CanEditReview`, `CanRespondToReview`) pour isoler l'accès au niveau granulaire de chaque objet.
