# Chapitre I : Contexte Général et Outils Technologiques

## Groupe 10 — Module Intégration WhatsApp (Notifications)

---

## 1.1 Introduction

Ce rapport présente le travail réalisé par le **Groupe 10** dans le cadre du projet de fin d'études « Smart Local Platform for Service Providers ». Notre module vise à doter la plateforme de capacités étendues de communication en s'interfaçant avec l'écosystème **WhatsApp Business**.

Ce chapitre introduit la problématique adressée, dévoile le contexte de l'application à Tiaret, et présente les choix d'architecture et technologiques sélectionnés pour aboutir à cet objectif.

---

## 1.2 Contexte et Problématique

### 1.2.1 Contexte Local

Dans la wilaya de Tiaret, WhatsApp s'impose comme une application de messagerie dominante chez les usagers et artisans. Toutefois, le flux de communication en marge des prestations (confirmation, évaluation, rappels) reste entièrement manuel, menant fréquemment à de potentiels manques d'information pour les différentes parties prenantes de la prestation.

### 1.2.2 Problématique Identifiée

Sans un canal robuste de notification, on observe :
1. **Un suivi difficile** de l'avancement de la réservation par les usagers.
2. **De la friction administrative** dans le suivi d'événements sensibles (modification de mot de passe, rappels).
3. **Un manque d'implication post-service** (les clients oubliant souvent d'évaluer la prestation).

### 1.2.3 Objectif du Module WhatsApp (G10)

Notre module contourne ces points bloquants via :

| Fonction | Problème adressé |
|----------|-----------------|
| Rappels pro-actifs Automatiques | Transparence et suivi en temps réel |
| Prise en charge API Meta | Canal local préférentiel et omniprésent |
| Système de validation double canal | Sécurisation et relances (Mdp etc.) |
| Messages scénarisés/Templates | Modération stricte et absence de bruit |

---

## 1.3 Présentation Globale du Projet

### 1.3.1 Architecture Modulaire

Le projet est développé de manière collégiale et réparti sur **11 groupes**. Le module de notification WhatsApp joue le rôle de pivot relationnel:

```mermaid
graph TD
    G1["G1 : Core / Auth"]
    G3["G3 : Commandes"]
    G5["G5 : Messagerie interne"]
    G10["G10 : WhatsApp ★"]

    G1 -->|"Utilisateurs + Contacts"| G10
    G3 -->|"Changements d'états Commande"| G10
    G5 -->|"Notifications génériques"| G10
    G10 -->|"Envoi Webhooks/API"| Meta["Meta WhatsApp Cloud"]

    style G10 fill:#4CAF50,stroke:#333,stroke-width:3px,color:#fff
```

### 1.3.2 Dépendances avec les autres Groupes

Pour son bon fonctionnement, le module déploie ses triggers en relation avec :
- **Groupe 1 (Auth)** : Déclenchement aux processus d'enregistrement et lecture des droits utilisateurs.
- **Groupe 3 (Commandes)** : Interception du cycle de vie des Commandes (de la demande `demandee` à la clôture `terminee`).
- **Groupe 5 (Messagerie interne)** : Extension potentielle des notifications de réception de chat vers WhatsApp.

---

## 1.4 Outils et Technologies Utilisés

### 1.4.1 Backend

| Technologie | Version | Rôle dans le module G10 |
|-------------|---------|------------------------|
| **Python** | 3.12 | Langage de programmation |
| **Django** | 6.0.3 | Framework Backend global |
| **Django REST Framework** | 3.15 | Construction des Endpoints d'intégration |
| **WhatsApp Cloud API** | v19.0 | API Meta de distribution et webhook |

### 1.4.2 Mécanismes de notification et Intégration Meta API

L'intégration WhatsApp repose initialement sur l'obtention de clés de l'API officielle Meta. Avant de développer, il a été nécessaire de :
1. **Création du Compte Meta Developer** : Inscription sur le portail `developers.facebook.com`.
2. **Création d'une Application Business** et ajout du produit "WhatsApp".
3. **Récupération des Identifiants (Credentials)** : Récupération du **Token d'Accès Temporaire**, du **Phone Number ID**, et du **Business Account ID**. Ces identifiants ont étés configurés dans notre `settings.py` (via `WHATSAPP_API_TOKEN` et `WHATSAPP_PHONE_NUMBER_ID`).

La communication Backend est réalisée grâce aux concepts suivants :
- **Requêtes HTTP via `requests`** : L'API est simulée, et le format du payload Meta est généré puis fictivement transmit au Graph API via python `requests`.
- **Django Signals** : Exécution de triggers dynamiques liés aux modèles métiers existants, garantissant d'associer un événement asynchrone indépendant (ex: un utilisateur crée une réservation) avec le processus de communication.
- **Webhook Handlers** : Exposition d'un pont bidirectionnel apte à valider un token généré par Meta afin d'absorber les retours sur statut d'envoi.

### 1.4.3 Méthodologie de Travail

Le développement suit un plan d'action centré sur l'utilité, déployé sur de courtes itérations :

| Phase | Activités |
|-------|-----------|
| **Sprint 1** | Ouverture Developer Portal Meta, configuration des Templates |
| **Sprint 2** | Conception MCD spécifique au suivi d'abonnement (Opt-in) et messagerie |
| **Sprint 3** | Création des pipelines API et déploiement Webhook et Signaux |

---

## 1.5 Conclusion du Chapitre

Ce chapitre détaille les ambitions du Groupe 10 à travers l'implémentation de notifications transversales ciblant WhatsApp, pivot central d'une Smart Local Platform en Algérie. Les choix d'encapsulation (via les Django Signals) illustrent notre volonté d'éviter tout couplage rédhibitoire avec le cœur applicatif. Le chapitre suivant s'intéressera précisément aux choix conceptuels de notre base de données.
