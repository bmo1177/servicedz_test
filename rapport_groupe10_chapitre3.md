# Chapitre III : Réalisation et Tests

## Groupe 10 — Module Intégration WhatsApp (Notifications)

---

## 3.1 Introduction

Ce dernier chapitre passe en revue l'implémentation effective du module notification et du cycle asynchrone de dialogue, tout en expliquant les dispositions exposées via DRF et validées en vue du déploiement général.

---

## 3.2 Exposition API : Modèle et Endpoints

La souche applicative nommée `whatsapp` intègre divers points d'accès. Grâce à l’outil communautaire **Swagger**, l'arborescence fut auto-documentée sur les endpoints `/api/whatsapp/` :

- **`POST /send/`** : Interface unifiée (réservée Admin) pour adresser ponctuellement un utilisateur, ou forcer des renvois.
- **`POST /verify-phone/`** et **`/confirm-phone/`** : Assurer l'appropriation des identités de télécommunication via vérification en 2 étapes pour pallier les falsifications de réceptaires.
- **`GET / PUT /preferences/`** : Configuration du statut "Opt-In", géré de façon individuelle par le truchement de l’authentification usager standard (`IsAuthenticated`, `CanManageOwnPreferences`).
- **`GET /stats/`** : Exposition analytique de la résilience du canal et des charges estimées (en DZD).

---

## 3.3 Interface Webhook Meta

Pour se conformer aux directives "Cloud" de Meta, le point de terminaison HTTP `POST /api/whatsapp/webhook/` a été rendu public pour l'absorption des appels asynchrones (ex. notification de lue, ou distribuée).

Cette exposition implémente :
- La vérification native demandée par le *Facebook App Dashboard* (réponse avec le paramètre `hub.challenge` face à la bonne fourniture et intégrité de la chaine `hub.verify_token`).
- Le parage des réceptions `JSON` en retour des mises à jour des états d'envoi.

---

## 3.4 Environnements Pré-remplis (Templates)

L'incorporation logicielle du module est d'ores et déjà garantie par le fichier *templates.py* qui définit en brut, dans les conventions d'arabisation et de francisation du projet, les canevas récurrents de la Smart Platform : *booking_confirmation*, *review_reminder*, etc...

Ce bloc facilite les tests initiaux hors du cadran complexe d'approbations Meta.

---

## 3.5 Déroulement des Tests

La véracité des pipelines de communication et des modèles persistants à été contrôlée via plusieurs axes continus:

1. **Intégrité de Base de Données**
   Les scripts de révision Django `makemigrations whatsapp` & `migrate` ont étés déployés avec succès, créant les instances, l’indexation optimisée du modèle, et garantissant l'absence de conflit.

2. **Endpoints de Droits**
   Déploiement de simulations d'envoi HTTP sur Postman vers un profil. On vérifie la réponse `HTTP_403_FORBIDDEN` pour garantir la restriction selon l'accès administrateur adéquat, protégeant ainsi le quota Meta du vandalisme.

3. **Boucle Locale (Signaux) et Simulation Meta**
   Simulations d'interaction en simulant une transition unitaire de `Commande`. Validation de la bascule de flux qui génère des *WhatsAppMessage* statufiés `SENT`.
   En arrière-plan, l'API Meta est simulée via la librairie Python `requests` (Endpoint formatté `https://graph.facebook.com/v19.0/{PHONE_ID}/messages` + entête HTTP `Authorization: Bearer Token`) ce qui permet le fonctionnement sans impliquer de véritables frais en dev.

---

## 3.6 Conclusion Générale

La plateforme globale est désormais capable, via ce module souple, transparent et sécurisé, d’étayer les interactions avec des communications instantanées au plus proche du mode de fonctionnement privilégié par la clientèle locale à Tiaret. Le respect de conventions et de séparation des préoccupations rend la solution viable pour son raccordement au front-end et aux tableaux de bord administratifs finaux.
