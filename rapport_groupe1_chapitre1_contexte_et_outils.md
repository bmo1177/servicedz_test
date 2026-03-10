# Chapitre I : Contexte Général et Choix Technologiques

---

## 1.1 Introduction Générale

L'ère numérique a profondément transformé les modes de consommation et de mise en relation entre les individus et les professionnels. Pourtant, dans de nombreuses villes algériennes — et particulièrement à **Tiaret** —, le recours aux prestataires de services locaux (plombiers, électriciens, coiffeurs, réparateurs, enseignants à domicile, etc.) repose encore en grande partie sur le **bouche-à-oreille** et les **réseaux informels**. Ce mode de fonctionnement, bien qu'ancré dans la culture locale, présente des limitations structurelles majeures : opacité des prix, absence de traçabilité, difficulté à évaluer la qualité d'un prestataire avant de faire appel à ses services, et exclusion des nouveaux entrants du marché.

Face à ce constat, le projet **« Smart Local Platform for Service Providers »** se propose de concevoir et de développer une **marketplace numérique de services locaux**, spécifiquement adaptée au contexte socio-économique de la wilaya de Tiaret. Cette plateforme vise à centraliser l'offre et la demande de services, à instaurer un climat de confiance grâce à un système d'avis vérifiés, et à offrir des outils intelligents — notamment basés sur l'intelligence artificielle — pour la recommandation et la mise en relation.

Ce premier chapitre a pour objectif de poser le **cadre contextuel** du projet : nous y présentons la problématique identifiée, les objectifs poursuivis, l'organisation méthodologique adoptée, ainsi que les choix technologiques effectués, chacun étant justifié d'un point de vue académique et technique.

---

## 1.2 Problématique et Objectifs

### 1.2.1 Problématique

Le secteur des services à la personne et des métiers artisanaux à Tiaret souffre de plusieurs dysfonctionnements structurels :

- **L'informalité du marché** : la majorité des transactions s'effectuent sans cadre contractuel, sans facture et sans garantie de recours en cas de litige. Ce phénomène, largement documenté dans la littérature économique nord-africaine, freine la professionnalisation du secteur.
- **Le déficit de confiance** : en l'absence de système de notation ou d'historique vérifiable, le demandeur de service n'a aucun moyen objectif d'évaluer la fiabilité ou la compétence d'un prestataire avant d'engager une transaction.
- **La fragmentation de l'information** : les prestataires communiquent via des canaux dispersés (réseaux sociaux, petites annonces, affiches), rendant la recherche pour le consommateur chronophage et inefficace.
- **L'exclusion numérique des artisans** : de nombreux prestataires qualifiés ne disposent d'aucune vitrine numérique, ce qui les prive d'une clientèle potentielle et ne reflète pas la qualité réelle de leurs compétences.

### 1.2.2 Objectifs du projet

Le projet « Smart Local Platform » poursuit les objectifs suivants :

| # | Objectif | Description |
|---|----------|-------------|
| O1 | **Centralisation** | Créer un annuaire unifié et structuré des prestataires de services locaux de la wilaya de Tiaret. |
| O2 | **Confiance** | Mettre en place un système d'avis, de notations et de vérification des profils pour instaurer la transparence. |
| O3 | **Accessibilité** | Proposer une plateforme accessible via le web (React) et le mobile (React Native / Expo), couvrant ainsi le maximum d'utilisateurs. |
| O4 | **Intelligence** | Intégrer des mécanismes de recommandation basés sur l'intelligence artificielle pour personnaliser l'expérience utilisateur. |
| O5 | **Communication** | Offrir un système de messagerie instantanée (chat en temps réel) entre demandeurs et prestataires. |
| O6 | **Administration** | Fournir un tableau de bord d'administration complet pour la modération, la gestion des utilisateurs et le suivi des indicateurs clés. |

---

## 1.3 Organisation du Projet

### 1.3.1 Approche Agile et Sprint Unique

Le projet a été conduit selon une **méthodologie Agile**, adaptée au contexte académique d'un projet de fin d'études. Plus précisément, l'équipe a opté pour un **sprint unique de 8 semaines**, structuré en phases itératives :

1. **Semaines 1-2** : Analyse des besoins, rédaction du cahier des charges, et conception préliminaire (diagrammes UML, MCD MERISE).
2. **Semaines 3-5** : Développement itératif des modules backend (API REST) et frontend (interfaces web et mobile).
3. **Semaines 6-7** : Intégration des modules, tests fonctionnels et corrections.
4. **Semaine 8** : Tests finaux, rédaction de la documentation et préparation de la soutenance.

Cette approche, bien que simplifiée par rapport au framework Scrum canonique, a permis de bénéficier des avantages de l'agilité : livraisons incrémentales, rétrospectives régulières et adaptation continue aux retours.

### 1.3.2 Répartition en 11 Groupes de Travail

Afin de paralléliser le développement et de responsabiliser chaque sous-équipe, le projet a été découpé en **11 groupes fonctionnels**, chacun en charge d'un module cohérent du système :

| Groupe | Module | Responsabilité principale |
|--------|--------|--------------------------|
| **G1** | Core / Authentification | Modèle utilisateur personnalisé, inscription, connexion, JWT, gestion des rôles (ENUM), réinitialisation de mot de passe, audit des connexions. |
| **G2** | Profils Prestataires | Profil étendu du prestataire (OneToOne vers Utilisateur), catégories de services trilingues, gestion des services offerts (CRUD), disponibilités hebdomadaires, documents de vérification, workflow de validation admin. |
| **G3** | Demandeurs & Commandes | Profil demandeur, cycle de vie des commandes (demandée → acceptée → en cours → terminée/annulée), système de propositions/enchères, suivi chronologique des commandes, recherche multicritère de services, gestion des favoris. |
| **G4** | Avis & Notations | Système d'évaluation (étoiles, commentaires), modération, statistiques agrégées. |
| **G5** | Messagerie / Chat | Messagerie en temps réel entre utilisateurs (WebSocket / Django Channels). |
| **G6** | Intelligence Artificielle | Moteur de recommandation, suggestions personnalisées, analyse de sentiments sur les avis. |
| **G7** | Recherche & Filtrage | Recherche avancée (géolocalisation, catégories, mots-clés), filtres dynamiques. |
| **G8** | Réservation / Commandes | Gestion du cycle de vie d'une commande (demande, acceptation, en cours, terminée, annulée). |
| **G9** | Notifications | Notifications push (mobile), e-mail et in-app pour les événements clés du système. |
| **G10** | Administration & Dashboard | Panel d'administration avancé, KPIs, gestion des utilisateurs et modération. |
| **G11** | Géolocalisation & Wilayas | Gestion des référentiels géographiques (Wilayas, Communes), services basés sur la localisation. |

```mermaid
graph LR
    subgraph "Architecture Modulaire du Projet"
        G1["G1: Core/Auth"]
        G2["G2: Prestataires"]
        G3["G3: Demandeurs"]
        G4["G4: Avis"]
        G5["G5: Chat"]
        G6["G6: IA"]
        G7["G7: Recherche"]
        G8["G8: Réservations"]
        G9["G9: Notifications"]
        G10["G10: Admin"]
        G11["G11: Géolocalisation"]
    end

    G1 --> G2
    G1 --> G3
    G2 --> G4
    G2 --> G8
    G3 --> G8
    G8 --> G4
    G4 --> G6
    G5 --> G9
    G8 --> G9
    G7 --> G11
    G2 --> G7
    G10 --> G1
```

Cette architecture modulaire assure une **séparation des préoccupations** (*Separation of Concerns*), facilite le travail en parallèle et réduit les dépendances inter-équipes, un principe fondamental de l'ingénierie logicielle moderne.

---

## 1.4 Choix Technologiques : Justification Académique

Le choix de la stack technologique constitue une décision architecturale de premier ordre, influençant les performances, la maintenabilité, la sécurité et l'évolutivité du système. Chaque composant de notre stack a été sélectionné selon des critères rigoureux.

### 1.4.1 Backend : Django et Django REST Framework (DRF)

**Django** est un framework web Python de type *full-stack*, conçu selon le paradigme **MVT** (Model-View-Template). Son adoption dans ce projet se justifie par plusieurs arguments académiques et techniques :

- **ORM (Object-Relational Mapping) intégré** : l'ORM de Django offre une abstraction élégante de la couche de persistance, permettant de manipuler la base de données relationnelle via des objets Python. Cela réduit les risques d'injection SQL et accélère considérablement le développement. L'utilisation de migrations versionnées garantit la cohérence du schéma lors du travail collaboratif.
- **Panel d'administration natif** : Django fournit un panneau d'administration auto-généré à partir des modèles définis, ce qui constitue un atout considérable pour le *back-office* du projet (module G10). Ce panneau est extensible et personnalisable, permettant la création d'interfaces d'administration sophistiquées sans développement frontend supplémentaire.
- **Sécurité intégrée** : Django embarque des protections natives contre les vulnérabilités les plus courantes du OWASP Top 10 : protection CSRF, échappement XSS, prévention des injections SQL, gestion sécurisée des sessions et hachage des mots de passe (PBKDF2 par défaut, compatible avec bcrypt et Argon2).
- **Écosystème mature** : avec plus de 18 ans de développement actif, Django bénéficie d'une communauté vaste, d'une documentation exhaustive et d'un écosystème de packages tiers abondant (*django-cors-headers*, *django-filter*, *dj-rest-auth*, etc.).

**Django REST Framework (DRF)** étend Django pour la construction d'APIs RESTful. Il apporte :

- Un système de **sérialiseurs** puissant pour la validation et la transformation des données.
- Des **vues génériques** et des **ViewSets** qui implémentent les opérations CRUD standard avec un minimum de code.
- Un mécanisme de **permissions** granulaire (IsAuthenticated, IsAdminUser, permissions personnalisées) essentiel pour le contrôle d'accès basé sur les rôles.
- Un **routeur automatique** qui génère les URLs conformément aux conventions REST.
- Le support natif de l'**authentification JWT** via la bibliothèque *djangorestframework-simplejwt*.

### 1.4.2 Base de Données : PostgreSQL

**PostgreSQL** a été retenu comme Système de Gestion de Base de Données Relationnelle (SGBDR) pour les raisons suivantes :

- **Conformité ACID** : PostgreSQL garantit l'Atomicité, la Cohérence, l'Isolation et la Durabilité des transactions, un prérequis pour un système de réservation et de paiement.
- **Types de données avancés** : le support natif du format JSON/JSONB, des tableaux, des types géographiques (via PostGIS) et des champs UUID est particulièrement pertinent pour notre projet (stockage de métadonnées flexibles, géolocalisation).
- **Extensibilité** : l'extension **PostGIS** transforme PostgreSQL en un véritable système d'information géographique, directement exploitable pour les fonctionnalités de géolocalisation du module G11.
- **Performances et scalabilité** : PostgreSQL offre des performances supérieures à MySQL/MariaDB sur les requêtes complexes impliquant des jointures multiples, des sous-requêtes et des opérations d'agrégation — scénarios fréquents dans une marketplace.
- **Intégration native avec Django** : PostgreSQL est le SGBDR recommandé par la documentation officielle de Django et bénéficie d'un support de premier ordre dans l'ORM.

### 1.4.3 Frontend Web : React avec Vite

**React**, développé par Meta (anciennement Facebook), est une bibliothèque JavaScript déclarative pour la construction d'interfaces utilisateur composées de **composants réutilisables**. Le choix de React se justifie par :

- **Architecture à base de composants** : chaque élément de l'interface est encapsulé dans un composant autonome, favorisant la réutilisabilité, la testabilité et la maintenabilité du code.
- **DOM virtuel** : le mécanisme de réconciliation (*Virtual DOM*) de React optimise les mises à jour du DOM réel, offrant des performances d'affichage supérieures pour les interfaces interactives.
- **Écosystème riche** : React dispose d'un écosystème mature (React Router, Context API, bibliothèques de composants UI) qui accélère le développement.
- **Marché de l'emploi** : React est la bibliothèque frontend la plus adoptée au niveau mondial (enquête Stack Overflow 2024), un critère pertinent pour la formation professionnelle des étudiants.

**Vite** a été préféré à Create React App (CRA) comme outil de *build* pour plusieurs raisons techniques :

- **Démarrage instantané** : Vite utilise les modules ES natifs du navigateur en développement, éliminant le *bundling* à froid et réduisant le temps de démarrage à quelques millisecondes.
- **HMR ultra-rapide** : le *Hot Module Replacement* de Vite est significativement plus rapide que celui de Webpack (CRA), améliorant la productivité du développeur.
- **Build optimisé** : en production, Vite utilise Rollup pour générer des bundles optimisés avec *tree-shaking*, *code-splitting* et minification.
- **CRA est déprécié** : depuis 2023, l'équipe React ne recommande plus CRA pour les nouveaux projets, rendant Vite le choix standard *de facto*.

### 1.4.4 Frontend Mobile : React Native avec Expo

**React Native** permet de développer des applications mobiles natives pour iOS et Android à partir d'une base de code JavaScript/TypeScript unique. Ce choix est motivé par :

- **Réutilisabilité du code** : une grande partie de la logique métier (services API, gestion d'état, utilitaires) est partagée entre l'application web React et l'application mobile React Native, réduisant considérablement l'effort de développement.
- **Rendu natif** : contrairement aux solutions hybrides (Cordova, Ionic), React Native génère des composants natifs (UIView sur iOS, Android.View sur Android), offrant des performances et une expérience utilisateur proches du natif.
- **Compétences transversales** : la maîtrise de React permet une transition naturelle vers React Native, réduisant la courbe d'apprentissage pour les développeurs de l'équipe.

**Expo** est un framework et une plateforme construits au-dessus de React Native, apportant :

- **Simplification du workflow** : Expo élimine la nécessité de configurer Xcode (iOS) ou Android Studio, simplifiant drastiquement l'environnement de développement.
- **Expo Go** : application client permettant le test en temps réel sur appareils physiques sans compilation native.
- **EAS (Expo Application Services)** : services cloud pour le *build*, la soumission aux stores et les mises à jour OTA (*Over-The-Air*).

### 1.4.5 Synthèse de la Stack Technologique

```mermaid
graph TB
    subgraph "Client - Couche Présentation"
        WEB["Application Web<br/>React + Vite"]
        MOBILE["Application Mobile<br/>React Native + Expo"]
    end

    subgraph "Serveur - Couche Métier"
        API["API RESTful<br/>Django REST Framework"]
        AUTH["Authentification<br/>JWT (SimpleJWT)"]
        WS["WebSocket<br/>Django Channels"]
    end

    subgraph "Données - Couche Persistance"
        DB["Base de Données<br/>PostgreSQL"]
        CACHE["Cache<br/>Redis"]
    end

    WEB -->|"HTTP/HTTPS"| API
    MOBILE -->|"HTTP/HTTPS"| API
    WEB -->|"WebSocket"| WS
    MOBILE -->|"WebSocket"| WS
    API --> AUTH
    API --> DB
    WS --> CACHE
    API --> CACHE
```

| Couche | Technologie | Version | Justification clé |
|--------|------------|---------|-------------------|
| Backend | Django | 5.x | Robustesse, sécurité, ORM puissant |
| API | Django REST Framework | 3.15+ | Sérialiseurs, permissions, routage REST |
| Auth | SimpleJWT | 5.x | Tokens JWT stateless, refresh sécurisé |
| Base de données | PostgreSQL | 16+ | ACID, PostGIS, types avancés |
| Frontend Web | React + Vite | 18+ / 5+ | Composants réutilisables, build rapide |
| Frontend Mobile | React Native + Expo | 0.73+ / SDK 50+ | Code partagé, rendu natif |
| Temps réel | Django Channels + Redis | — | WebSocket pour le chat |

---

## 1.5 Conclusion du Chapitre

Ce premier chapitre a permis de poser les fondations contextuelles et techniques du projet « Smart Local Platform for Service Providers ». Nous avons identifié une **problématique concrète et documentée** — l'informalité et l'opacité du marché des services locaux à Tiaret — et formulé des **objectifs clairs et mesurables** pour y répondre.

L'organisation du projet en **11 groupes fonctionnels** opérant au sein d'un **sprint Agile de 8 semaines** a permis de structurer efficacement le travail d'une équipe nombreuse, tout en maintenant la cohésion architecturale du système.

Enfin, les **choix technologiques** — Django/DRF, PostgreSQL, React/Vite et React Native/Expo — ont été justifiés non seulement par leurs mérites techniques intrinsèques, mais aussi par leur adéquation avec les exigences du projet : sécurité, performance, maintenabilité et accessibilité multiplateforme.

Le chapitre suivant s'attachera à présenter l'**analyse et la conception** du système, en s'appuyant sur une approche hybride combinant les formalismes **UML** (pour les traitements) et **MERISE** (pour les données).

---

> **Références bibliographiques du chapitre :**
>
> - Django Software Foundation. (2024). *Django Documentation*. https://docs.djangoproject.com/
> - Fielding, R. T. (2000). *Architectural Styles and the Design of Network-based Software Architectures*. Thèse de doctorat, University of California, Irvine.
> - PostgreSQL Global Development Group. (2024). *PostgreSQL Documentation*. https://www.postgresql.org/docs/
> - Meta Open Source. (2024). *React Documentation*. https://react.dev/
> - Expo. (2024). *Expo Documentation*. https://docs.expo.dev/
