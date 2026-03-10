# Rapport Groupe 7 : Application Mobile (React Native)
## Chapitre 1 : Contexte, Objectifs et Stack Technique

### 1.1 Contexte du Projet
Dans le cadre de la plateforme "Tiaret Services", l'application mobile représente un canal crucial pour l'accessibilité des services en temps réel. Elle permet aux demandeurs de poster des requêtes rapidement et aux prestataires de gérer leurs interventions en déplacement.

### 1.2 Objectifs du Groupe 7
L'objectif principal était de développer une application mobile multi-plateforme (Android/iOS) performante, intuitive et synchronisée avec le backend existant. Les priorités étaient :
- Une authentification sécurisée et persistante.
- Une interface fluide pour la gestion des commandes.
- L'intégration des fonctionnalités natives (Caméra, Galerie photo).
- Une réutilisation maximale de la logique métier du frontend Web (Groupe 6).

### 1.3 Stack Technique et Choix Technologiques
Nous avons opté pour un écosystème moderne et robuste :
- **React Native & Expo** : Pour un développement rapide et une compatibilité cross-platform.
- **React Native Paper** : Bibliothèque de composants UI suivant les directives de Material Design pour un rendu premium.
- **React Navigation** : Gestion des flux d'authentification et de navigation par onglets (Bottom Tabs).
- **Zustand & Context API** : Gestion de l'état global et de l'authentification.
- **Axios** : Client HTTP pour la communication avec l'API Django REST Framework.
- **Expo SecureStore** : Stockage sécurisé des tokens JWT sur l'appareil.
- **Expo ImagePicker & Camera** : Capture et sélection de photos pour illustrer les besoins de services.

### 1.4 Avantages de l'Architecture
Le choix d'Expo permet une itération rapide avec le "Fast Refresh" et simplifie grandement la gestion des permissions et des librairies natives, tout en offrant la possibilité de générer un APK Android facilement pour la démonstration finale.
