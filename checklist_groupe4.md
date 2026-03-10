# Checklist — Groupe 4 : Avis & Feedback

## 1. Base de Données & Modèles (✅ Terminé)
- [x] Création du modèle `Avis` (avec validation note 1-5 et `est_verifie`)
- [x] Contrainte d'unicité sur `(commande, id_auteur)`
- [x] Validation dans `clean()` pour s'assurer que `commande.statut == 'terminee'`
- [x] Création du modèle `ReponseAvis` (OneToOne avec Avis)
- [x] Création du modèle `Signalement` (avec motifs et statuts)
- [x] Création du modèle `StatistiquesPrestataire` (cache des notes)
- [x] Intégration dans `schema.sql` (avec clés étrangères et index)
- [x] Exécution des migrations Django

## 2. API & Serializers (✅ Terminé)
- [x] `AvisCreateSerializer` (validation commande terminée)
- [x] `AvisReadSerializer` (avec noms auteur/cible et réponse incluse)
- [x] `AvisUpdateSerializer` (validation note 1-5)
- [x] `ReponseAvisCreateSerializer`
- [x] `SignalementCreateSerializer` (empêcher l'auto-signalement)
- [x] `SignalementAdminSerializer`
- [x] `PrestataireStatsSerializer`

## 3. Vues & Endpoints (✅ Terminé)
- [x] **Demandeurs :**
  - [x] `POST /api/avis/` : Créer un avis
  - [x] `GET /api/avis/` : Lister ses avis
  - [x] `GET /api/avis/commande/<id>/` : Voir l'avis d'une commande
  - [x] `GET/PUT/DELETE /api/avis/<id>/` : Gérer son avis
- [x] **Prestataires :**
  - [x] `GET /api/avis/prestataire/<id>/` : Voir les avis publics
  - [x] `GET /api/prestataire/<id>/stats/` : Obtenir les statistiques agrégées en temps réel
  - [x] `POST/PUT /api/avis/<id>/reponse/` : Répondre à un avis
- [x] **Modération (Signalements) :**
  - [x] `POST /api/avis/<id>/signaler/` : Signaler un avis
  - [x] `GET /api/admin/avis/signalements/` : Lister les signalements (Admin)
  - [x] `PUT /api/admin/avis/signalements/<id>/` : Traiter un signalement (Admin)
- [x] **Documentation API (Swagger) :**
  - [x] Endpoints visibles dans Swagger UI (`/api/docs/`) avec les tags applicables (`@extend_schema`)

## 4. Sécurité & Permissions (✅ Terminé)
- [x] `IsReviewOwner` : Seul l'auteur peut modifier/supprimer son avis
- [x] `CanEditReview` : Modification possible uniquement pendant 7 jours
- [x] `CanRespondToReview` : Seul le prestataire de la commande peut répondre
- [x] `IsAdminRole` : Sécurisation des endpoints de modération

## 5. Administration Django (✅ Terminé)
- [x] Enregistrement de `Avis` avec filtres et inlines (`ReponseAvisInline`)
- [x] Enregistrement de `ReponseAvis`
- [x] Enregistrement de `Signalement` avec actions d'administration (approuver/rejeter)
- [x] Enregistrement de `StatistiquesPrestataire`

## 6. Documentation & Rapports (✅ Terminé)
- [x] `rapport_groupe4_chapitre1.md` : Contexte, Objectifs et Technologies
- [x] `rapport_groupe4_chapitre2.md` : Analyse UML (Cas d'utilisation, Séquence, Classes) et MERISE
- [x] `rapport_groupe4_chapitre3.md` : Implémentation, API Endpoint et Tests

## 7. Tests d'Intégration (✅ Terminé)
- [x] Test du workflow complet `tests/test_avis_integration.py`
- [x] Vérification de la création d'avis limités à "terminee"
- [x] Vérification des réponses et de la modération (Signaler -> Admin Traite)
