# Chapitre 1 : Introduction et Contexte — Messagerie Interne (Chat)

## 1.1 Introduction

Dans la cadre du développement de la plateforme de mise en relation **Smart Local Platform for Service Providers (Tiaret)**, la communication directe entre demandeurs de services et prestataires est un aspect fondamental pour assurer le bon déroulement des prestations. Le module de Messagerie Interne (Groupe 5) prend en charge cette communication de bout en bout de de façon traçable, sécurisée, et asynchrone.

Plutôt que d'obliger les utilisateurs à communiquer via des canaux externes (téléphone, réseaux sociaux), la plateforme intègre un système de discussion rattaché à chaque commande. Cela permet de :
1. **Centraliser les échanges :** Garder un historique clair et associé à une prestation spécifique.
2. **Garantir la sécurité et la modération :** Possibilité de signaler les comportements inappropriés.
3. **Faciliter le suivi :** Notification en cas de nouveaux messages et indications de lecture des messages envoyés.

## 1.2 Objectifs du Module (Groupe 5)

Les principaux objectifs fonctionnels du module de messagerie interne sont :

- **Échanges textuels et multimédias :** Permettre l'envoi de messages de type texte, image ou fichier entre un destinataire et un expéditeur liés par une commande.
- **Suivi des lectures :** Suivi granulaire (marquer comme lu) avec horodatage de la lecture pour chaque message.
- **Gestion des conversations :** Génération automatique d'une conversation dès lors qu'une commande est initiée, et maintien de compteurs de non-lus.
- **Système de notification :** Création d'un système de notification push pour informer les utilisateurs des nouveaux messages.
- **Modération et Signalement :** Dispositif permettant aux utilisateurs de signaler facilement les messages indésirables, spams ou cas de harcèlement, centralisable et traitable par les administrateurs.
- **Gestion du Cycle de Vie des Messages :** Possibilité de modifier et supprimer (soft delete) un message par son auteur.

## 1.3 Intégration avec les autres groupes

Le module de Chat s'intègre parfaitement et dépend d'autres composants clés de l'architecture :

| Dépendance | Interactions requises |
| :--- | :--- |
| **Groupe 1 (Authentification)** | Jointure avec le modèle `Utilisateur` (expéditeur, destinataire, signaleur). Utilisation de la permission `IsAdminRole` pour la modération. |
| **Groupe 3 (Commandes)** | Association stricte de chaque message/conversation à une `Commande`. Validation d'accès au chat (seuls demandeur et prestataire de la commande peuvent discuter). |
| **Groupes 6 & 7 (Frontends)** | Consommation des APIs via un système de "Polling" régulier pour maintenir le chat en temps quasi-réel, affichage des notifications. |

## 1.4 Choix Technologiques

Pour la réalisation de ce composant, la stack standard ainsi que de fortes optimisations ont été déployées :

- **API Polling :** Face à la complexité de WebSocket (ex: Django Channels, Redis) et pour garantir une stabilité maximale du projet dans un délai serré (7-10 jours), le choix d'un **polling HTTP (toutes les 3s)** a été retenu pour simuler le temps réel tout en s'exécutant sur l'infrastructure standard.
- **Django ORM Constraints :** Validation stricte (`CHECK`) pour empêcher l'envoi d'un message à soi-même et assurer l'unicité de la relation expéditeur/destinataire par commande.
- **Soft Delete :** Le champ `est_supprime` est privilégié à une véritable suppression SQL afin de préserver l'historique de la conversation pour d'éventuels litiges.
- **Permissions granulaires :** Utilisation de permissions DRF sur mesure comme `IsMessageOwner`, `IsMessageDestinataire` ou encore `CanAccessCommandeChat`.
