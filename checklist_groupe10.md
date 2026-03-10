# ✅ Checklist — Groupe 10 : WhatsApp API Integration

> **Approche :** API Meta Cloud + Webhooks + Django Signals
> **Stack :** Django 6.0.3 + DRF + PostgreSQL 17 + WhatsApp Cloud API
> **Délai estimé :** 7–10 jours

---

## 0. 🚀 Configuration API Meta Cloud

- [x] **Création du Compte** : S'inscrire sur Facebook/Meta for Developers.
- [x] **Création d'App** : Créer une application de type "Business".
- [x] **Ajout Produit WhatsApp** : Ajouter WhatsApp à l'application.
- [x] **Génération de Token** : Obtenir un Temporary Access Token ou System User Token.
- [x] **Attribution des variables** : Renseigner `WHATSAPP_API_TOKEN` et `WHATSAPP_PHONE_NUMBER_ID` dans `settings.py`.

---

## 1. 🗄️ Base de Données & Modèles

- [x] Table `user_whatsapp_preference` — Préférences de notification de l'utilisateur
- [x] Table `whatsapp_template` — Catalogue des modèles de messages WhatsApp
- [x] Table `whatsapp_message` — Historique et tracking des envois (statuts, coûts)

**Fichiers :**
- [x] `whatsapp/models.py` — UserWhatsAppPreference, WhatsAppTemplate, WhatsAppMessage

---

## 2. 🔌 Endpoints API & Webhooks

- [x] Endpoint `POST /api/whatsapp/send/` — Envoi forcé de message
- [x] Endpoint `POST /api/whatsapp/verify-phone/` — Envoi de code de vérification
- [x] Endpoint `POST /api/whatsapp/confirm-phone/` — Vérification du code
- [x] Endpoint `GET/PUT /api/whatsapp/preferences/` — Gestion des préférences utilisateur
- [x] Endpoints `GET/POST/PUT /api/whatsapp/templates/` — Gestion CRUD des modèles
- [x] Endpoint `GET /api/whatsapp/messages/` — Historique d'envoi
- [x] Endpoint `GET /api/whatsapp/stats/` — Statistiques d'envoi et de facturation
- [x] Endpoint `WEBHOOK /api/whatsapp/webhook/` — Réception des événements Meta WhatsApp

**Fichiers :**
- [x] `whatsapp/views.py` — Vues pour chaque interaction
- [x] `whatsapp/webhook.py` — Handler du Webhook
- [x] `whatsapp/urls.py` — Routes `/api/whatsapp/*`

---

## 3. 🛡️ Permissions et Sécurité

- [x] `CanManageWhatsApp` — Réservé aux administrateurs pour les statistiques et le catalogue de templates
- [x] `CanManageOwnPreferences` — L'utilisateur ne peut ajuster que ses propres paramètres
- [x] Handler de vérification de l'intégrité du webhook (token Meta)

**Fichiers :**
- [x] `whatsapp/permissions.py`
- [x] `whatsapp/webhook.py`

---

## 4. ⚡ Déclencheurs et Signaux (Triggers)

- [x] Signal à la création d'un utilisateur -> Initier les préférences de notification
- [x] Signal changement `Commande` -> Envoi de confirmations (demande initiée, acceptée, terminée)

**Fichiers :**
- [x] `whatsapp/signals.py`

---

## 5. ⚙️ Sérialiseurs et Templates

- [x] Modèles de messages multilingues (Français, Arabe) hardcodés avec traduction adaptée localement (Tiaret)
- [x] Vérification de payload des endpoints via sérialiseurs

**Fichiers :**
- [x] `whatsapp/serializers.py`
- [x] `whatsapp/templates.py`

---

## 6. 🖥️ Administration Django

- [x] Vue détaillée des préférences utilisateurs
- [x] Gestion du catalogue de templates
- [x] Historique global de l'envoi en lecture seule

**Fichiers :**
- [x] `whatsapp/admin.py`

---

## 7. ⚙️ Configuration Django

- [x] Application `whatsapp` enregistrée
- [x] Exécution des signaux via `apps.py`
- [x] Routes liées dans le routeur principal

**Fichiers :**
- [x] `whatsapp/apps.py`
- [x] `config/urls.py`
- [x] `config/settings.py`

---

## 8. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte et description
- [x] Chapitre 2 — Architecture et conception
- [x] Chapitre 3 — Implémentation et tests

**Fichiers :**
- [x] `rapport_groupe10_chapitre1.md`
- [x] `rapport_groupe10_chapitre2.md`
- [x] `rapport_groupe10_chapitre3.md`

---

## 📁 Récapitulatif des Fichiers Groupe 10

```
A9/
├── whatsapp/
│   ├── __init__.py
│   ├── apps.py                ✅ Configuration
│   ├── models.py              ✅ Modèles (Préférences, Messages, Templates)
│   ├── serializers.py         ✅ Sérialiseurs DRF
│   ├── views.py               ✅ Vues API
│   ├── urls.py                ✅ Routes /api/whatsapp/*
│   ├── permissions.py         ✅ Permissions personnalisées
│   ├── webhook.py             ✅ Handler du webhook Meta
│   ├── signals.py             ✅ Automatisation des envois
│   ├── templates.py           ✅ Templates de messages prédéfinis
│   └── admin.py               ✅ Panel admin
├── config/
│   ├── settings.py            ✅ Installation app
│   └── urls.py                ✅ Inclusion route
├── rapport_groupe10_chapitre1.md ✅
├── rapport_groupe10_chapitre2.md ✅
├── rapport_groupe10_chapitre3.md ✅
└── checklist_groupe10.md      ✅ Ce fichier
```

> **Statut Groupe 10 : ✅ COMPLET** — Tous les fichiers et branchements nécessaires sont achevés.
