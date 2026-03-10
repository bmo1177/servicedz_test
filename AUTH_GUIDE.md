# 🔐 Guide d'Authentification API — Groupe 1

> **Base URL :** `http://localhost:8000/api`
> **Swagger UI :** `http://localhost:8000/api/docs/`
> **Auth :** JWT (SimpleJWT) — Header `Authorization: Bearer <token>`

---

## Endpoints Disponibles

| Méthode | URL | Auth | Description |
|---------|-----|------|-------------|
| `POST` | `/auth/register/` | ❌ | Inscription (customer ou contractor) |
| `POST` | `/auth/login/` | ❌ | Connexion → access + refresh tokens |
| `GET` | `/auth/me/` | ✅ | Infos utilisateur connecté + profil |
| `POST` | `/auth/token/refresh/` | ❌ | Rafraîchir le token access |
| `POST` | `/auth/password-reset/` | ❌ | Demander un reset mot de passe |
| `POST` | `/auth/password-reset/confirm/` | ❌ | Confirmer le reset avec token |

---

## 1. Inscription

```http
POST /api/auth/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "MonMotDePasse123",
  "nom": "Benali",
  "prenom": "Ahmed",
  "telephone": "0555123456",
  "role": "customer"
}
```

**Rôles autorisés :** `customer` (demandeur) ou `contractor` (prestataire).

**Réponse (201) :**
```json
{
  "id_utilisateur": "a1b2c3d4-...",
  "email": "user@example.com",
  "nom": "Benali",
  "prenom": "Ahmed",
  "role": "customer",
  "est_actif": true,
  "date_inscription": "2026-03-06T08:00:00+01:00",
  "profil": {
    "id_profil": "e5f6g7h8-...",
    "bio": null,
    "commune": null,
    "commune_nom": null,
    "created_at": "2026-03-06T08:00:00+01:00"
  }
}
```

---

## 2. Connexion (Login)

```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "MonMotDePasse123"
}
```

**Réponse (200) :**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

> **Le token `access` contient :** `user_id`, `nom`, `prenom`, `role`
> **Durée de vie :** access = 1 jour, refresh = 7 jours

---

## 3. Requête Authentifiée (Me)

```http
GET /api/auth/me/
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Réponse (200) :** même format que l'inscription.

---

## 4. Rafraîchir le Token

```http
POST /api/auth/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJhbGciOiJIUzI1NiIs..."
}
```

**Réponse (200) :**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

## 5. Réinitialisation Mot de Passe

**Étape 1 — Demande :**
```http
POST /api/auth/password-reset/
Content-Type: application/json

{ "email": "user@example.com" }
```

**Étape 2 — Confirmation :**
```http
POST /api/auth/password-reset/confirm/
Content-Type: application/json

{
  "token": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "new_password": "NouveauMotDePasse456"
}
```

---

## Intégration dans Votre Code

### Python (requests)
```python
import requests

BASE = 'http://localhost:8000/api'

# Login
res = requests.post(f'{BASE}/auth/login/',
    json={'email': 'user@example.com', 'password': 'MonMotDePasse123'})
token = res.json()['access']

# Requête authentifiée
headers = {'Authorization': f'Bearer {token}'}
me = requests.get(f'{BASE}/auth/me/', headers=headers)
print(me.json())
```

### JavaScript (fetch)
```javascript
const BASE = 'http://localhost:8000/api';

// Login
const res = await fetch(`${BASE}/auth/login/`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({email: 'user@example.com', password: 'MonMotDePasse123'})
});
const {access} = await res.json();

// Requête authentifiée
const me = await fetch(`${BASE}/auth/me/`, {
    headers: {'Authorization': `Bearer ${access}`}
});
console.log(await me.json());
```

### React (Axios avec interceptor)
```javascript
import axios from 'axios';

const api = axios.create({baseURL: 'http://localhost:8000/api'});

api.interceptors.request.use(config => {
    const token = localStorage.getItem('access_token');
    if (token) config.headers.Authorization = `Bearer ${token}`;
    return config;
});

// Après login, stocker le token :
// localStorage.setItem('access_token', data.access);

// Utilisation :
const {data: user} = await api.get('/auth/me/');
```

---

## Permissions Disponibles (pour vos vues)

```python
from accounts.permissions import (
    IsAdminRole,         # Admins uniquement
    IsContractor,        # Prestataires uniquement
    IsCustomer,          # Demandeurs uniquement
    IsContractorOrAdmin, # Prestataires + Admins
    HasModulePermission, # Permission Django spécifique
)

# Exemple d'utilisation dans votre views.py :
class MaVue(APIView):
    permission_classes = [IsContractor]
    # → Seuls les prestataires peuvent accéder
```

---

## Erreurs Courantes

| Code | Signification | Solution |
|------|---------------|----------|
| `401` | Token absent ou expiré | Ajouter `Authorization: Bearer <token>` ou rafraîchir |
| `403` | Permissions insuffisantes | Vérifier le rôle de l'utilisateur |
| `400` | Données invalides | Vérifier le format JSON envoyé |
| CORS | Bloqué par le navigateur | Le serveur autorise déjà toutes les origines en dev |

---

## Compte Admin (Développement)

```
Email :    admin@tiaret.dz
Mot de passe : admin123
Rôle :     admin
Admin URL : http://localhost:8000/admin/
```
