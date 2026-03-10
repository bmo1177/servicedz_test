# Chapitre 3 : Implémentation, API, Polling et Sécurité

Ce chapitre détaille la réalisation technique du module de chat, du choix d'architecture réseau jusqu'à la sécurisation rigide des endpoints.

## 3.1 Approche Technique : Polling vs WebSocket

Dans le cahier des charges d'une messagerie "Temps Réel", la technologie WebSocket est souvent le standard absolu. Toutefois, face aux contraintes de délai strict du projet et à la complexité de provisionnement d'infrastructure (besoin d'un broker Redis, gestion des Channels Django, etc.), une approche alternative robuste a été privilégiée : le **Polling HTTP asynchrone**. 

**Avantages du Polling :**
- Développement prédictible en Django Rest Framework (DRF) standard.
- Pas de surcharge d'infrastructure : le système utilise les mêmes routes API que le reste de la plateforme (sans serveurs ws://).
- Une requête toutes les 3 secondes offre une sensation suffisante de temps réel pour cette utilisation ciblée.
- Facilite l'intégration par le Groupe 6 (React) et le Groupe 7 (React Native) grâce à de simples Hooks (ex: `setInterval` ou React Query).

## 3.2 Développement de l'API (Endpoints)

L'implémentation DRF expose 14 endpoints pour la messagerie et la gestion administrative :

### Vues Opérationnelles :
- `GET /api/chat/conversations/` & `GET /api/chat/conversations/{commande_id}/` pour obtenir le listing des chats actifs et leurs derniers statuts.
- `GET /api/chat/messages/{commande_id}/` pour la récupération d'un historique de message avec pagination.
- `POST /api/chat/messages/` est la vue fondamentale pour l'insertion de nouveaux messages.`
- Les actions CRUD spécifiques `PUT/DELETE` sur `/api/chat/messages/{id}/` permettent respectivement de modifier et d'appliquer le soft-delete (l'endpoint de suppression fait un UPDATE masqué).
- Mise a jour des lectures en lot via `PUT /api/chat/messages/{commande_id}/read-all/` qui marque l'ensemble de l'historique de la session comme lu.

### Notifications et Signalements :
- Les notifications générées par signaux se récupèrent sur `/api/chat/notifications/` et offrent les statuts lu/non-lu.
- Les signalements se postent unitairement sur `/api/chat/messages/{id}/signaler/`.

### Vues d'Administration :
Le panel d'administration dédié permet de visualiser les litiges :
- `GET /api/admin/chat/signalements/`
- `PUT /api/admin/chat/signalements/{id}/` (Le staff peut acter les mesures de modération telles qu'un avertissement de l'utilisateur ou la suppression physique du message).

## 3.3 Sérialiseurs (ModelSerializers)

Les serializers DRF (`MessageSerializer`, `ConversationSerializer`, etc.) effectuent le gros du travail de formatting et validation :
- **Intégration d'un champ calculé dynamique :** Le serializer des messages intègre une propriété dynamique `est_moi` très utile pour l'interface client (frontend) pour colorer/aligner les bulles de messages sans avoir à revérifier l'ID à chaque fois.
- **Validation métiers strictes :** Dans la méthode `validate()` du serializer d'envoi de messages, la couche application vérifie expressément l'appartenance de `request.user` à la `Commande`.

## 3.4 Sécurité, Permissions et Signaux Django

Une série de permissions customisées (`permissions.py`) assurent l'opacité et l'inviolabilité des conversations des utilisateurs de la plateforme :

1. **`CanAccessCommandeChat`** : Vérifie que le demandeur de l'endpoint est soit le client de la commande (`demandeur`), soit l'exécutant (`prestataire`). Un tiers recevra un HTTP 403.
2. **`IsMessageOwner`** : Bloque l'action `PUT` (modification) et `DELETE` (suppression) pour un individu qui n'est pas l'émetteur original du message.
3. **`IsMessageDestinataire`** : Permet de restreindre l'action "marquer comme lu".

Enfin, l'automatisation s'appuie sur le système de **Signaux Django (`signals.py`)** : la connexion via une fonction `post_save` permet de réagir à la première interaction sur une nouvelle commande pour forcer l'allocation d'une ligne "Conversation", ainsi que réagir silencieusement à la sauvegarde de chaque Objet `Message` pour incrémenter instantanément le serveur de `Notification`.

Cette architecture API REST, combinée à une base structurellement verrouillée, offre un module Messagerie performant, inviolable et rapide à brancher sur n'importe quel Client riche.
