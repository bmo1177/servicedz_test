# Chapitre II : Analyse et Conception du Module IA

## Groupe 11 — Module IA & Recommandations

---

## 2.1 Introduction

Ce chapitre se concentre sur l'architecture logique de notre module. Contrairement aux groupes de gestion transactionnelle (Commandes, Paiements), le module IA opère principalement en *lecture seule* sur des masses de données disparates pour y extraire de l'intelligence (« Smart Data »). 

Il est donc crucial de modéliser intelligemment le **flux de données** et les **algorithmes de ciblage**.

---

## 2.2 Modélisation du Système de Cache et Historique

### 2.2.1 Objectif des tables ajoutées

Pour ne pas affecter les performances en temps réel du serveur Web, il est préjudiciable de recalculer des tables croisées complètes par requête individuelle. Nous avons conçu les tables secondaires ci-après :

- **Table `Recommandation`** : 
  Vise à traquer le *Feedback Loop* du demandeur. Est-ce qu'une recommandation a été cliquée ? Ceci pourra corriger le ML plus tard. Elle stocke le nom de l'algorithme source et un seuil de confiance.
- **Table `MLModelCache`** : 
  Sert de tampon temporaire stockant un dictionnaire prédéterminé pour l'inférence (historique d'inférences par catégories pour rejouabilité immédiate sans rappeler le modèle).

### 2.2.2 Modèle Conceptuel de Données (MCD partiel - IA)

```mermaid
erDiagram
    UTILISATEUR ||--o{ RECOMMANDATION : "reçoit"
    PRESTATAIRE ||--o{ RECOMMANDATION : "est suggéré"
    SERVICE_OFFRE ||--o{ RECOMMANDATION : "est lié"
    
    RECOMMANDATION {
        UUID id_recommandation
        String type_recommandation
        Decimal score_confiance
        String raison
        Boolean est_cliquee
        DateTime expires_at
    }
```

---

## 2.3 Conception des Algorithmes de Recommandation

Notre approche se divise en **quatre piliers distincts**. La stratégie retenue combine leur exécution dans une fonction de fusion.

### 2.3.1 Filtrage Collaboratif ("Item-Item" & "User-User")
Le module recherche les utilisateurs aux préférences équivalentes. L'ORM va :
1. Isoler les `Avis >= 4/5` du profil actuel.
2. Lister les `id_utilisateur` qui ont aussi noté ce prestataire favorablement.
3. Extraire d'autres prestataires que ce sous-groupe a aimés mais que l'utilisateur actuel ne connaît pas encore.

### 2.3.2 Filtrage par Contenu ("NLP & Vector Search")
Basé sur la classe Postgres `SearchRank` couplée avec les mots-clés d'une offre. 
- *Scénario :* Le visiteur consulte la page de "Plomberie générale".
- *Résultat :* Le moteur renvoie les 10 annonces de plomberie avec la racine morphologique (lexème) la plus proche en français (`config='french'`).

### 2.3.3 Basé sur la Popularité ("Trending")
Analyse le trafic des **7 derniers jours**.
- Aggrégation factorisée : `Count('commandes_recues') * 0.7 + Avg('avis') * 10`.
- Évite l'effet "Billet de complaisance" grâce à un lissage temporel.

### 2.3.4 Modélisation du "Cold Start" (Nouveau Venu)
L'intelligence du système réside dans l'aiguillage. L'algorithme vérifie en temps réel le ratio : `historique_commande + historique_avis`. Si le total est de 0, l'API ne cherche ni à faire du collaboratif ni à cibler du ML, elle procède au *fallback immédiat* vers du Trending + Géolocalisation (Commune cible de l'utilisateur).

---

## 2.4 Conception du Modèle Machine Learning Predictif

Le ML intégré vise l'**Évaluation Tarifaire Automatisée**.

**Pourquoi `RandomForestRegressor` ?**
Face à des datasets partiels, les Forêts Aléatoires gèrent brillamment la variance et ne requièrent pas de normalisation complexe. 
1. **Features vectorisées :** Le niveau de `Commune` (Numérique), le type de `Catégorie`, et le niveau `Urgence` (1,2,3).
2. **Label Y :** Le `budget_dzd` observé sur des commandes "terminées".
3. **Inférence :** Retourne un tableau d'écarts-types (`min`, `max`, `avg`) qui sera exploité sur l'interface Demandeur pour jauger si un prix affiché est raisonnable ou excessif.

---

## 2.5 Conclusion du Chapitre

La robustesse du module G11 provient de sa non-dépendance à l'IA "Magique" (trop incertaine). En mêlant de la requête relationnelle complexe (Collaboratif, NLP et Localisation) avec une touche calculée de Machine Learning encapsulé (`joblib`), nous avons l'assurance technique de répondre avec fiabilité et à très faible latence (< 150 ms intra-DB).

Le chapitre III détaille l'implémentation effective, la structuration fonctionnelle Python et le rendu de l'API.
