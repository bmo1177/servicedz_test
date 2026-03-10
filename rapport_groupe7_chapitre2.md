# Rapport Groupe 7 : Application Mobile (React Native)
## Chapitre 2 : Architecture Mobile et Conception

### 2.1 Architecture Logique
L'application repose sur une architecture en couches facilitant la maintenance et la réutilisabilité :
- **Navigation (Navigation Layer)** : Utilisation d'un `AppNavigator` central pilotant soit un `AuthStack` (Public), soit un `DemandeurTabs` / `PrestataireTabs` selon le rôle de l'utilisateur.
- **Services (API Layer)** : Un client Axios centralisé (`api.js`) configuré avec des intercepteurs pour injecter automatiquement le token JWT récupéré depuis le stockage sécurisé.
- **Contexte (State Layer)** : L' `AuthContext` gère le cycle de vie de la session, incluant l'initialisation asynchrone au démarrage de l'application.

### 2.2 Conception des Flux de Navigation
```mermaid
graph TD
    A[Démarrage App] --> B{Token Présent?}
    B -- Non --> C[AuthStack]
    B -- Oui --> D[Chargement Profil]
    C --> E[Login / Register]
    D --> F{Rôle?}
    F -- Demandeur --> G[DemandeurTabs]
    F -- Prestataire --> H[PrestataireTabs]
    F -- Admin --> I[AdminHome]
    
    G --> G1[Accueil / Services]
    G --> G2[Commander / Photo]
    G --> G3[Mes Commandes]
    G --> G4[Profil]
    
    H --> H1[Tableau de Bord]
    H --> H2[Mes Services]
    H --> H3[Jobs Entrants]
    H --> H4[Profil / Vérification]
```

### 2.3 Interface Utilisateur (UI/UX)
Nous avons privilégié une interface épurée avec des retours visuels clairs (ActivityIndicators, HelperTexts, Snackbars). Les formulaires sont optimisés pour le mobile avec des `KeyboardAvoidingView` pour éviter que le clavier ne masque les champs de saisie.

### 2.4 Sécurité des Données
Les informations sensibles, notamment le token d'accès et le token de rafraîchissement, sont stockées via `expo-secure-store`, qui utilise les mécanismes de chiffrement natifs (Keychain sur iOS, Keystore sur Android), garantissant une isolation totale par rapport aux autres applications.
