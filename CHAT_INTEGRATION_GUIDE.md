# 🚀 Guide d'Intégration Messagerie (Chat) — Groupes 6 & 7

Ce document sert de guide de référence pour l'intégration du module **Messagerie Interne** au sein des Frontends Web (React) et Mobile (React Native). L'approche retenue pour le temps réel est du **Polling HTTP Asynchrone**. 

---

## 1. Flux Essentiel du Polling

Pour pallier l'absence de WebSockets, la méthode recommandée est d'utiliser un hook ou un système de "query" (comme React Query / SWR) avec un `refetchInterval`.

**Comportement recommandé :**
- **Sur l'écran du Chat actif :** Exécuter `GET /api/chat/messages/{commande_id}/` toutes les **3 secondes**.
- **Sur le reste de l'application :** Exécuter `GET /api/chat/notifications/` toutes les **30 secondes** pour afficher les indicateurs de nouveaux messages globaux.

Exemple (React Query) :
```javascript
import { useQuery } from '@tanstack/react-query';

const fetchMessages = async (commandeId) => {
    const response = await ax.get(`/api/chat/messages/${commandeId}/`);
    return response.data;
};

export function useChat(commandeId) {
    return useQuery(['chatMessages', commandeId], () => fetchMessages(commandeId), {
        refetchInterval: 3000, 
        enabled: !!commandeId, 
    });
}
```

---

## 2. Endpoints Courants & Méthodes

Tous les endpoints nécessitent un Header `Authorization: Bearer <token>`.

### Obtenir l'historique d'une commande
**Requête :** `GET /api/chat/messages/{commande_id}/`
**Réponse attendue (Liste) :**
```json
[
  {
    "id": "uuid-du-message",
    "contenu": "Bonjour, êtes-vous disponible ce jeudi ?",
    "date_envoi": "2026-03-07T12:00:00Z",
    "est_lu": true,
    "est_moi": true, // Très pratique pour aligner vos bulles (Droite/Gauche)
    "type_message": "text",
    "piece_jointe_url": null,
    "est_supprime": false
  }
]
```

### Envoyer un message
**Requête :** `POST /api/chat/messages/`
**Body JSON :**
```json
{
  "commande": "uuid-de-la-commande",
  "destinataire": "uuid-du-destinataire", // Facultatif si le backend le déduit, sinon obligatoire
  "contenu": "Voici un message de test",
  "type_message": "text"
}
```

### Marquer l'ensemble des messages d'une conversation comme "Lus"
Pour réinitialiser les compteurs quand l'utilisateur ouvre une conversation.
**Requête :** `PUT /api/chat/messages/{commande_id}/read-all/`

---

## 3. Gestion Front-End des Propriétés Avancées

- **Le Soft-Delete (`est_supprime`) :** Si `est_supprime` est `true`, modifiez l'affichage du contenu par un message générique tel que *"Ce message a été supprimé"*. Vous devez utiliser l'endpoint `DELETE /api/chat/messages/{id}/` pour déclencher ce processus (Action réservée à l'expéditeur).
- **Modification de Message (`PUT /api/chat/messages/{id}/`) :** Autorisez la modification d'un message uniquement si `est_moi === true`. 
- **Bouton Signalement :** Ajoutez et liez toute option "Signaler" à `POST /api/chat/messages/{id}/signaler/` en envoyant dans le payload `{ "motif": "spam" | "harcelement" | "inapproprie" }`.

---

## 4. Notifications Globales

Lorsque l'utilisateur n'est pas dans un Chat précis, alertez-le d'une nouvelle interaction.
**Requête :** `GET /api/chat/notifications/`
*Astuce : Vous pouvez appeler `PUT /api/chat/notifications/read-all/` pour vider la "cloche" de notifications de l'utilisateur !*

> **✅ Statut de l'API : Fonctionnelle & Validée.** N'hésitez pas à solliciter le Groupe 5 si vous avez besoin d'endpoints statistiques ou de paramètres spéciaux.
