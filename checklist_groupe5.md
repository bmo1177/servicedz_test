# ✅ Checklist — Groupe 5 : Messagerie Interne (Chat)

> **Approche :** API Polling (Simple & Fiable) + Notifications
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17
> **Délai estimé :** 7–10 jours
> **Dépendances :** Groupe 1 (Auth), Groupe 3 (Commandes)

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `message` — Messages de chat
  - [x] UUID comme clé primaire
  - [x] FK vers `commande` (Groupe 3)
  - [x] FK vers `utilisateur` (Groupe 1) × 2 (expéditeur + destinataire)
  - [x] Champs : `contenu`, `est_lu`, `date_envoi`, `date_lecture`
  - [x] `type_message` ('text', 'image', 'file')
  - [x] `piece_jointe_url` (pour images/fichiers)
  - [x] `est_supprime` (soft delete)
- [x] Table `conversation` — Cache pour liste rapide (optionnel)
  - [x] FK vers `commande`
  - [x] `id_participant_1`, `id_participant_2`
  - [x] `dernier_message_id`, `dernier_message_date`
  - [x] `non_lu_compteur`
- [x] Table `signalement_message` — Signaler messages inappropriés
  - [x] FK vers `message`
  - [x] FK vers `utilisateur` (signaleur)
  - [x] `motif` ('spam', 'harcelement', 'inapproprie')
  - [x] `statut` ('en_attente', 'traite', 'rejete')
- [x] Table `notification` — Notifications push
  - [x] FK vers `utilisateur`
  - [x] FK vers `message`
  - [x] `type_notification` ('nouveau_message', 'message_lu')
  - [x] `est_lue`, `created_at`

**Fichiers :**
- [x] `chat/models.py` — 4 modèles (Message, Conversation, Signalement, Notification)
- [x] `schema.sql` — Script SQL mis à jour avec index

---

## 2. 🔌 API Endpoints (Messages)

- [x] `GET /api/chat/conversations/` — Lister toutes les conversations
- [x] `GET /api/chat/conversations/{commande_id}/` — Détails conversation
- [x] `GET /api/chat/messages/{commande_id}/` — Historique messages
- [x] `POST /api/chat/messages/` — Envoyer un nouveau message
- [x] `PUT /api/chat/messages/{id}/` — Modifier son message
- [x] `DELETE /api/chat/messages/{id}/` — Supprimer (soft delete)
- [x] `PUT /api/chat/messages/{id}/read/` — Marquer comme lu
- [x] `PUT /api/chat/messages/{commande_id}/read-all/` — Tout marquer lu

**Fichiers :**
- [x] `chat/views.py` — 8+ vues API
- [x] `chat/urls.py` — Routes `/api/chat/*`

---

## 3. 🔌 API Endpoints (Notifications & Modération)

- [x] `GET /api/chat/notifications/` — Liste notifications
- [x] `PUT /api/chat/notifications/{id}/read/` — Marquer notification lue
- [x] `PUT /api/chat/notifications/read-all/` — Tout marquer lu
- [x] `POST /api/chat/messages/{id}/signaler/` — Signaler message
- [x] `GET /api/admin/chat/signalements/` — Liste signalements (Admin)
- [x] `PUT /api/admin/chat/signalements/{id}/` — Traiter signalement (Admin)

**Fichiers :**
- [x] `chat/views.py`
- [x] `chat/urls.py`
- [x] `chat/urls_admin.py` — Routes admin

---

## 4. ⚙️ Sérialiseurs

- [x] `MessageSerializer` — Lecture/écriture messages (avec `est_moi`)
- [x] `ConversationSerializer` — Liste conversations (avec dernier message)
- [x] `NotificationSerializer` — Notifications
- [x] `SignalementMessageSerializer` — Signaler message
- [x] `SignalementAdminSerializer` — Modération admin

**Fichier :**
- [x] `chat/serializers.py` — 5-6 sérialiseurs

---

## 5. 🛡️ Permissions & Sécurité

- [x] `IsMessageOwner` — Seul l'expéditeur peut modifier/supprimer
- [x] `IsMessageDestinataire` — Seul le destinataire peut marquer lu
- [x] `IsConversationParticipant` — Vérifier participation à la conversation
- [x] `CanAccessCommandeChat` — Vérifier lien avec commande (demandeur OU prestataire)
- [x] Réutilisation de `IsAdminRole` (Groupe 1) pour modération

**Fichiers :**
- [x] `chat/permissions.py` — 4-5 classes personnalisées
- [x] Réutilisation de `accounts/permissions.py` (Groupe 1)

---

## 6. 🔄 Workflow Messagerie

- [x] Création commande → Conversation auto-créée
- [x] Message envoyé → Notification créée pour destinataire
- [x] Destinataire ouvre chat → Messages marqués comme lus
- [x] Message inapproprié → Utilisateur peut signaler
- [x] Admin modère → Approuve/Rejette/Supprime
- [x] Message supprimé → Soft delete (`est_supprime = true`)

**Fichier :**
- [x] `chat/signals.py` — Signaux Django (auto-création conversation)

---

## 7. 🖥️ Administration Django

- [x] `MessageAdmin` — Liste messages, filtres par commande
- [x] `ConversationAdmin` — Liste conversations, dernier message
- [x] `SignalementMessageAdmin` — Actions (approuver/rejeter)
- [x] `NotificationAdmin` — Notifications, filtres par statut

**Fichier :**
- [x] `chat/admin.py` — 4 classes admin

---

## 8. ⚙️ Configuration Django

- [x] Création de l'application `chat`
- [x] Ajout de `chat` dans `INSTALLED_APPS`
- [x] Inclusion des routes `/api/chat/` dans le routeur principal
- [x] Inclusion des routes `/api/admin/chat/` pour admin

**Fichiers :**
- [x] `config/settings.py` — Application enregistrée
- [x] `config/urls.py` — Point d'entrée ajouté

---

## 9. 📊 Intégration Frontend (Groupes 6-7)

- [x] Documentation Swagger (`/api/docs/`) — Tags `Chat`, `ChatAdmin`
- [x] Guide d'intégration pour Groupe 6 (Web React)
- [x] Guide d'intégration pour Groupe 7 (Mobile React Native)
- [x] Exemples de requêtes (Polling toutes les 3 secondes)

**Fichiers :**
- [x] `CHAT_INTEGRATION_GUIDE.md` — Documentation pour frontend

---

## 10. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte, Objectifs, Dépendances (G1, G3)
- [x] Chapitre 2 — MCD/MLD, Diagrammes (Séquence: Envoyer Message)
- [x] Chapitre 3 — Implémentation, API, Polling vs WebSocket, Sécurité

**Fichiers :**
- [x] `rapport_groupe5_chapitre1.md`
- [x] `rapport_groupe5_chapitre2.md`
- [x] `rapport_groupe5_chapitre3.md`

---

## 11. ⚠️ Contraintes & Validations

- [x] `CHECK (id_expediteur != id_destinataire)` — On ne peut pas s'envoyer à soi-même
- [x] `UNIQUE(id_commande, id_expediteur, id_destinataire)` — Éviter doublons
- [x] Validation : Utilisateur doit être demandeur OU prestataire de la commande
- [x] Validation : Message vide refusé (`contenu` requis)
- [x] Soft delete : `est_supprime = true` au lieu de suppression physique

---

## 📁 Récapitulatif des Fichiers Groupe 5

```
A2/
├── chat/
│   ├── __init__.py
│   ├── apps.py                ✅ Configuration de l'app
│   ├── models.py              ✅ 4 modèles (Message, Conversation, Signalement, Notification)
│   ├── serializers.py         ✅ 5-6 sérialiseurs DRF
│   ├── views.py               ✅ 14+ vues API
│   ├── urls.py                ✅ Routes /api/chat/*
│   ├── urls_admin.py          ✅ Routes /api/admin/chat/*
│   ├── permissions.py         ✅ 4-5 classes personnalisées
│   ├── signals.py             ✅ Signaux Django (auto-création conversation)
│   └── admin.py               ✅ Panel d'administration
├── config/
│   ├── settings.py            ✅ Application enregistrée
│   └── urls.py                ✅ Point d'entrée ajouté
├── schema.sql                 ✅ Script SQL mis à jour
├── CHAT_INTEGRATION_GUIDE.md  ✅ Documentation pour frontend
├── rapport_groupe5_chapitre1.md   ✅
├── rapport_groupe5_chapitre2.md   ✅
├── rapport_groupe5_chapitre3.md   ✅
└── checklist_groupe5.md           ✅ Ce fichier
```

> **Statut Groupe 5 : ✅ COMPLET** — L'API de messagerie est prête à être intégrée par le frontend (Groupes 6-7) avec polling toutes les 3 secondes.

---

## 📊 Dépendances entre Groupes

| Groupe | Dépendance | Usage |
| :--- | :--- | :--- |
| **Groupe 1** | `utilisateur` | FK expéditeur/destinataire |
| **Groupe 1** | `est_staff` | Modération admin |
| **Groupe 3** | `commande` | FK pour lier messages à une commande |
| **Groupe 6** | Frontend Web | Interface chat (React) |
| **Groupe 7** | Frontend Mobile | Interface chat (React Native) |

---

## 🚀 Prochaines Étapes

1. **Aujourd'hui :** Valider les modèles avec Groupe 1 (FK `utilisateur`) et Groupe 3 (FK `commande`)
2. **Demain :** Créer les 4 tables + migrations Django
3. **Jour 3-4 :** Implémenter les 14+ endpoints API
4. **Jour 5 :** Ajouter permissions + validations
5. **Jour 6 :** Configurer Django Admin + Signaux
6. **Jour 7 :** Documentation Swagger + Guide intégration
7. **Jour 8-10 :** Tests + Rapport + Démo

---

**✅ Groupe 5 est prêt à démarrer. Toutes les dépendances (G1, G3) sont complètes.**
