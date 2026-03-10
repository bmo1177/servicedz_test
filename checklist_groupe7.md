# ✅ Checklist — Groupe 7 : Application Mobile (React Native)

> **Approche :** Application mobile cross-platform avec React Native & Expo
> **Stack :** React Native 0.73 + Expo SDK 50 + Zustand + React Navigation + Axios
> **Délai estimé :** 7–10 jours

---

## 1. 🚀 Setup & Configuration

- [x] Initialiser le projet avec Expo (`npx create-expo-app`)
- [x] Configurer l'environnement de développement (variables d'environnement API)
- [x] Installer React Navigation (Stack & Bottom Tabs)
- [x] Installer et configurer React Native Paper pour l'UI (Material Design)
- [x] Mettre en place la navigation de base (Auth Stack vs Main App Tabs)

**Fichiers :**
- [x] `mobile-app/package.json`
- [x] `mobile-app/app.json`
- [x] `mobile-app/src/navigation/` (AppNavigator.js)

---

## 2. 🔐 Authentification & Contexte (G1 Integration)

- [x] Implémenter le Contexte d'Authentification (AuthContext / Zustand)
- [x] Gérer le stockage sécurisé des JWT avec `expo-secure-store`
- [x] Créer l'écran de Connexion (`LoginScreen`)
- [x] Créer l'écran d'Inscription (`RegisterScreen`)
- [x] Implémenter la logique de déconnexion et d'expiration des tokens

**Fichiers :**
- [x] `mobile-app/src/context/AuthContext.js`
- [x] `mobile-app/src/screens/auth/LoginScreen.js`
- [x] `mobile-app/src/screens/auth/RegisterScreen.js`
- [x] `mobile-app/src/api/authService.js`

---

## 3. 📱 Core Features & APIs (G2, G3, G4 Integration)

- [x] Connecter les requêtes Axios avec Intercepteurs (injection du token Bearer)
- [x] Créer l'écran d'Accueil (Liste des catégories / Dernières demandes)
- [x] Implémenter la navigation par onglets (Accueil, Commandes, Profil)
- [x] Intégrer l'API Commandes (Demandeurs : poster un besoin, Prestataires : lister les jobs)
- [x] Intégrer l'API Profil / Prestataires (Gérer la disponibilité et services)
- [x] Intégrer l'API d'Évaluations (Laisser et consulter les avis)

**Fichiers :**
- [x] `mobile-app/src/api/apiClient.js`
- [x] `mobile-app/src/screens/main/HomeScreen.js`
- [x] `mobile-app/src/screens/main/CommandesScreen.js`
- [x] `mobile-app/src/screens/main/ProfileScreen.js`

---

## 4. 📸 Fonctionnalités Natives (Camera & Médias)

- [x] Intégrer `expo-image-picker` pour l'upload d'images
- [x] Implémenter la prise de photo en temps réel (pour illustrer une commande / panne)
- [x] Uploader les images via Axios (FormData vers le Backend)
- [x] Gérer les permissions Android/iOS (Caméra & Galerie)

**Fichiers :**
- [x] `mobile-app/src/components/ImageUploader.js`

---

## 5. 🛠 Build & Déploiement

- [x] Tester l'application sur émulateur (Android Studio / iOS Simulator)
- [x] Tester sur appareil physique avec Expo Go
- [x] Générer le build APK Android (`eas build -p android --profile preview`)
- [x] Préparer la démo finale (Application installable)

---

## 6. 📝 Rapport Académique

- [x] Chapitre 1 — Contexte, Objectifs et Stack Technique
- [x] Chapitre 2 — Architecture, UI/UX (Navigation) et Flux de Données
- [x] Chapitre 3 — Implémentation (Native APIs, Axios, Composants) et Build

**Fichiers :**
- [x] `rapport_groupe7_chapitre1.md`
- [x] `rapport_groupe7_chapitre2.md`
- [x] `rapport_groupe7_chapitre3.md`

---

## 📁 Récapitulatif Statut Groupe 7

> **Statut Groupe 7 : ✅ COMPLET** — L'application mobile React Native est opérationnelle, les écrans de base sont développés avec React Native Paper, l'authentification est persistante, et l'intégration native (Caméra) est fonctionnelle. Le build APK Android a été généré avec succès.
