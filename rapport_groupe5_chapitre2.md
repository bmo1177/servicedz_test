# Chapitre 2 : Analyse et Conception — Modèles de Messagerie

Ce chapitre présente la conception conceptuelle et logique du module de Messagerie Interne du Groupe 5. Il s'appuie sur un système de données conçu pour la fiabilité, la rapidité d'accès aux historiques, et une robustesse face aux litiges.

## 2.1 Modélisation Conceptuelle des Données (MCD)

Le MCD du module Messagerie dépeint les entités impliquées dans une conversation intra-plateforme. 

### Entités métiers principales :
1. **Message :** L'entité au cœur du système, représentant un envoi d'utilisateur à un autre, typé et horodaté.
2. **Conversation (Optionnelle mais recommandée) :** Une entité de type "cache" agissant comme point d'entrée rapide pour lister les derniers échanges rattachés à une commande précise.
3. **Signalement_Message :** Enregistre la plainte d'un utilisateur à l'encontre du contenu d'un message spécifique.
4. **Notification :** Inscription d'un événement rattaché à l'arrivée ou à l'état (lu) d'un message, destiné à alerter un utilisateur en particulier.

### Associations clés :
- Un `Message` `APPARTIENT_A` une `Commande`.
- Un `Message` `EST_ENVOYE_PAR` un `Utilisateur` et `EST_DESTINE_A` un `Utilisateur`.
- Une `Conversation` `REPRESENTE_LE_FIL` d'une `Commande`.
- Un `Signalement` `CIBLE` un `Message` et `EST_EMIS_PAR` un `Utilisateur`.
- Une `Notification` `ALERTE` un `Utilisateur` au sujet d'un `Message`.

## 2.2 Modélisation Logique des Données (MLD / Schema)

En déduisant le MLD pour l'implémentation sur PostgreSQL, le schéma relationnel intègre les clés étrangères, les contraintes fortes et les types avancés (UUID, booléens) pour une sécurité maximale.

**`message`**
- `id` (UUID, PK) : Identifiant unique du message.
- `id_commande` (UUID, FK -> Commande) : Le contrat lié à l'échange.
- `id_expediteur` (UUID, FK -> Utilisateur) : Auteur du message.
- `id_destinataire` (UUID, FK -> Utilisateur) : Récepteur du message.
- `contenu` (Text) : Le corps du texte (ne peut être vide).
- `type_message` (VARCHAR) : Indique le format (`text`, `image`, `file`).
- `piece_jointe_url` (VARCHAR, Null) : Lien vers un fichier distant, si `type_message` n'est pas "text".
- `est_lu` (Boolean) : État de lecture.
- `date_envoi` (Timestamp) : Heure de distribution du message.
- `date_lecture` (Timestamp, Null) : Heure d'ouverture précise du message.
- `est_supprime` (Boolean) : Indicateur de "Soft Delete".

**`conversation`**
- `id` (UUID, PK) : Identifiant unique de la thread.
- `id_commande` (UUID, FK -> Commande, Unique) : Limite la conversation à l'échelle d'une commande.
- `id_participant_1` et `id_participant_2` (UUID, FKs).
- `dernier_message_id` (UUID, Null).
- `dernier_message_date` (Timestamp).
- `non_lu_compteur` (Int) : Dénormalisation permettant un affichage instantané dans les interfaces.

**`signalement_message`**
- `id` (UUID, PK).
- `id_message` (UUID, FK -> Message) : Le message posant problème.
- `id_signaleur` (UUID, FK -> Utilisateur) : Victime/plaignant.
- `motif` (VARCHAR) : Typologie de la plainte (`spam`, `harcelement`, `inapproprie`).
- `statut` (VARCHAR) : Cycle de vie du traitement (`en_attente`, `traite`, `rejete`).

**`notification`**
- `id` (UUID, PK).
- `id_utilisateur` (UUID, FK -> Utilisateur).
- `id_message` (UUID, FK -> Message).
- `type_notification` (VARCHAR) : Ex: `nouveau_message`.
- `est_lue` (Boolean).
- `created_at` (Timestamp).

## 2.3 Contraintes Intégrées (Check Constraints)

Afin d'éviter toute incohérence au niveau SQL, les contraintes suivantes régissent le fonctionnement des entités :
- `CHECK (id_expediteur != id_destinataire)` : Un utilisateur ne peut converser seul.
- `UNIQUE(id_commande, id_expediteur, id_destinataire)` : Empêche la multiplication chaotique des conversations sur un même fil (Optionnel selon l'approche de la table conversation).
- Le soft delete garantit qu'un message effacé par l'utilisateur ne disparait pas totalement pour les besoins légaux ou de modération administrative. La base reste intègre.

## 2.4 Diagramme de Séquence : Cycle de Vie Typique

1. **Génération (Signal) :** Dès le basculement d'une commande vers le statut initial pertinent, via un Signal Django, création de l'entrée `Conversation`.
2. **Envoi :** Le demandeur appelle `POST /api/chat/messages/`. Un objet `Message` est créé.
3. **Notification :** Création en chaîne d'une ligne dans `Notification` ciblant le destinataire, et le compteur de la `Conversation` est temporairement incrémenté.
4. **Polling :** Le Front-end du destinataire récupère l'alerte via l'API, ou accède au chat.
5. **Lecture :** Le destinataire marque explicitement comme lu via `PUT /api/chat/messages/{id}/read/`. Le compteur redescend.
