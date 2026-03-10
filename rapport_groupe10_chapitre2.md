# Chapitre II : Analyse et Conception

## Groupe 10 — Module Intégration WhatsApp (Notifications)

---

## 2.1 Introduction

Ce chapitre décrit l'architecture des données nécessaires au fonctionnement de l'API WhatsApp sans interférer avec la logique métier centrale de TIARET SERVICES. L'idée directrice repose sur l’**extension** ou l'embrayage asynchrone sur les structures des Groupes 1 et 3 plutôt que sur la redondance d'information.

---

## 2.2 Analyse des Besoins et Contraintes

L'usage d'un canal tiers comme WhatsApp Business soulève des besoins intrinsèques :

1. **Consentement explicite (Opt-in)** : Règle imposée par Meta; aucun message ne peut être transmis sans l'accord documenté du destinataire.
2. **Standardisation Template** : Les messages asynchrones ("Business-Initiated") nécessitent d'être préapprouvés sous forme de modèles.
3. **Traçabilité Financière** : Meta facture les conversations à posteriori ; il était donc vital de pouvoir auditer le coût local associé à ces échanges (en DZD).

---

## 2.3 Conception du Modèle de Données (MCD)

Le modèle évite l'éparpillement en consolidant le minimum requis pour G10 en 3 entités majeures :

### 2.3.1 Modèle `UserWhatsAppPreference`

Cette entité stocke isolément les métadonnées d'autorisation WhatsApp du client :
- Identifiant unique lié via clefs un-à-un (One-to-One) à l'utilisateur ciblé (Auth).
- Champ booléen de consentement d'envoi.
- Numéro formatté en E.164 (avec extension locale type `+213` par défaut).

### 2.3.2 Modèle `WhatsAppTemplate`

Catalogage de l'ensemble des trames de notification approuvées :
- Dénomination en clair (`booking_confirmation`, etc.) utile pour le backend.
- Variables associées à intervertir à la volée.
- Cycle de vie : en cours d'approbation `PENDING_APPROVAL`, ou validé `APPROVED`.

### 2.3.3 Modèle `WhatsAppMessage`

Table pivot enregistrant l'audit trail et associant de manière hétérogène une communication via l'API, avec une notification existante, un utilisateur, et éventuellement une commande précise. Elle tracke :
- L’heure d’acquittement, l'heure d'acheminement, et l'heure de lecture (récupérées asynchronement via webhook).
- Facturation en cours local.

---

## 2.4 Triggers et Automatisation (Signaux)

Le cœur applicatif est couplé au processus de communication externe au format Publish/Subscribe (observateur), intégré facilement au travers des **Django Signals** de la méthode `.save()` classique.

### 2.4.1 Cycle de Vie de la Commande (Groupe 3)

Un signal interceptant les changements de phase de `Commande` détermine l'action adéquate si une modification est avérée et finalisée (post-sauvegarde).
- *L'usager crée sa carte de commande?* → Envoi transparent du template *booking_confirmation* à son WhatsApp.
- *Le prestataire l'accepte?* → Envoi du message informatif d'acceptation *booking_accepted*.

### 2.4.2 Séparation de Préoccupation

La conception prévoit délibérément que les défaillances réseau avec les services Meta n'influencent pas du tout la confirmation des actions au sein de la base locale de l'application de base (résistance aux pannes). Une défaillance de réponse WhatsApp Cloud retournera une altération de l'audit-trail (`FAILED`).

---

## 2.5 Conclusion du Chapitre

Conçue comme une brique additive réactive à la plateforme, la modélisation se dédouane des contraintes dures en s'insérant via l'évènementiel des différents modèles centraux. L'utilisation du paramétrage via la base (templates) promet en outre une grande modularité à terme.
