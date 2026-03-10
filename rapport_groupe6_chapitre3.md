# Chapitre 3 : Implémentation et Intégration (Groupe 6)

## 3.1 Introduction
Le développement d'un frontal ne prend sa valeur que lorsqu'il interagit avec toutes les briques fonctionnelles d'une plateforme. Ce chapitre met en évidence l'implémentation pratique des composants React, l'exploitation des APIs REST fournies par les Groupes 1 à 4 pour concrétiser chaque "Workflow" (flot d'action), et les processus de validation qui ont été testés.

## 3.2 Intégration de l'Authentification (Groupe 1)
La gestion de l'identité des membres repose sur une couche d'authentification complète développée par le module Auth (Groupe 1).

*   **Connexion (Login.jsx) :** Réalisation d'un formulaire communiquant avec `POST /api/auth/login/`. Une fois la réponse 200 OK obtenue, le jeton `access_token` est stocké dans le `localStorage` de l'appareil. Le *React Toast* de Chakra UI est utilisé pour notifier les erreurs (ex: mot de passe invalide).
*   **Inscription (Register.jsx) :** Un selecteur natif intègre le mécanisme de "Rôle". L'appel est fait vers `POST /api/auth/register/` avec le choix Enuméré : `Demandeur` ou `Prestataire`.
*   **Password Reset :** L'implémentation de formulaires pour la requête de réinitialisation (`ForgotPassword.jsx`) et la création d'un nouveau mot de passe grâce à l'URI cliquée depuis l'email (`ResetPassword.jsx`).

## 3.3 Intégration des Fonctionnalités Prestataire (Groupe 2)
Le Prestataire modère ses services exposés. Un composant central `ServicesManage.jsx` exploite l'ensemble CRUD vers l'API des prestataires.

1.  **Liste des Services :** `GET /api/prestataires/services/`.
2.  **Création/Modification :** Gestion par un composant *Modal* de Chakra UI (`POST` et `PUT`).
3.  **Profil & Vérification :** Un champ de retour "Statut" sous forme de Badge (Jaune "En attente", Vert "Verifié") basé sur l'état validé ou non par les administrateurs après appel `PUT /api/prestataire/me/`.

## 3.4 Intégration des Flux "Commandes" (Groupe 3)
La base du système "Bid" où Client et Prestataire interagissent :

*   **Création de Demande :** `CreateCommande.jsx` transite les détails (budget, description, date) par le `POST /api/commandes/`.
*   **L'Offre Job Board (Prestataire) :** Dans `PrestataireJobs.jsx`, le Prestataire accède à `GET /api/commandes/?statut=Ouvert`. Un bouton "Faire une offre" déroule (`Collapse`) un formulaire rapide soumettant `POST /api/commandes/{id}/propositions/`.
*   **Acceptation Client :** Dans la page `CommandeDetails`, le demandeur accède aux offres et clique sur "Accepter", propulsant un `PATCH` qui scelle le job.

## 3.5 Intégration de la Modération et des Avis (Groupe 4 et Admin)
L'administrateur garde une supervision via son panneau `Dashboard`.

*   **Users Ban & Unban :** `AdminUsers.jsx` liste l'ensemble via `GET /api/admin/users/` (Groupe 1) et permet la suppression ou désactivation de sécurité.
*   **Avis Signalés :** La page `AdminReports.jsx` récupère les signalements `GET /api/admin/avis/signalements/` fournis par le Groupe 4. L'administrateur possède des boutons colorés intuitifs (Ignorer, Supprimer l'Avis) qui nettoient la table en temps réel.

## 3.6 Interface et Accessibilité Réactive (Responsive)
Tous les composants (Formulaires, Tableaux, Stacks) utilisent les propriétés adaptatives (breakpoints).
*   `useBreakpointValue` permet de rendre le menu de Sidebar caché sur Mobile (`display="none"`) et affiche à la place une icône "Hamburger", grâce au Hook `useDisclosure()` qui manipule l'ouverture/fermeture du tiroir sur smartphone.
*   Les largeurs des conteneurs (`maxW="container.md"`) assurent une lecture fluide.

*Note aux lecteurs : Les captures d'écran (Screenshots) du site web adaptatif sont intégrables directement à l'issue des tests de recette (UAT).*

## 3.7 Conclusion Générale
L'interface Web React livrée par le Groupe 6 répond de manière exhaustive et élégante aux attentes fixées. Tous les points névralgiques de communication entre l'écosystème Django et le Web ont été standardisés, produisant une base solide prête à la phase de déploiement et très réutilisable pour la future refonte Mobile (Groupe 7).
