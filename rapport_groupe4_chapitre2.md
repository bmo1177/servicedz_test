# Chapitre 2 : Analyse et Conception — Module Avis & Feedback

## 2.1 Analyse des Besoins et Cas d'Utilisation

L'analyse des processus métiers a permis d'extraire les besoins cruciaux encadrant le dépôt, la modification et le signalement d'un avis. Ces règles strictes garantissent l'intégrité de la note finale du prestataire.

### Diagramme de Cas d'Utilisation

```mermaid
usecaseDiagram
    actor Demandeur as "Demandeur (Client)"
    actor Prestataire as "Prestataire (Pro)"
    actor Admin as "Administrateur"
    
    package "Avis & Feedback (Groupe 4)" {
        usecase UC1 as "Laisser un avis (Note + Commentaire)"
        usecase UC2 as "Modifier son propre avis"
        usecase UC3 as "Répondre à un avis client"
        usecase UC4 as "Signaler un avis (Inapproprié/Spam)"
        usecase UC5 as "Traiter un signalement"
        usecase UC6 as "Consulter les statistiques (Moyenne, etc.)"
    }
    
    Demandeur --> UC1
    Demandeur --> UC2
    Demandeur --> UC4
    Demandeur --> UC6
    
    Prestataire --> UC3
    Prestataire --> UC4
    Prestataire --> UC6
    
    Admin --> UC5
    Admin --> UC4
    Admin --> UC6
    
    UC1 .> (Commande Terminée) : <<include>>
    UC2 .> (Dans les 7 jours) : <<include>>
```

**Description des Cas :**
1. **UC1 (Laisser un avis) :** Le demandeur valide une commande terminée ("terminee") et dépose sa note de 1 à 5 étoiles (rating).
2. **UC2 (Modifier son propre avis) :** L'auteur peut corriger son retour, mais cette action expire stricto-sensu après sept (7) jours initiaux.
3. **UC3 (Répondre à un avis) :** Le prestataire visé obtient un droit de réponse unique.
4. **UC4 (Signaler un avis) :** N'importe quel profil connecté repérant un abus (insulte, faux avis) peut remonter le commentaire aux modérateurs via un signalement.
5. **UC5 (Traiter un signalement) :** L'administrateur étudie le signalement. S'il est vérifié, l'avis mis en cause perd son statut public (`est_verifie = False`).

## 2.2 Séquence d'Évaluation d'un Prestataire

Le diagramme suivant trace la chronologie complète d'interactions entre le module "Commandes" (G3) et le module "Avis & Feedback" (G4).

```mermaid
sequenceDiagram
    participant D as Demandeur
    participant API as API Backend
    participant DB as PostgreSQL
    participant P as Prestataire
    
    Note over D, P: La Commande n°123 passe au statut 'terminee'
    
    D->>API: POST /api/avis/ (commande=123, note=5, comment="Très professionnel")
    API->>DB: Vérifier : Commande 123 == 'terminee' ?
    DB-->>API: Oui.
    API->>DB: Vérifier : Avis(D -> 123) existe déjà ?
    DB-->>API: Non.
    API->>DB: INSERT INTO avis (note=5, est_verifie=True)
    DB-->>API: Avis créé (ID 987)
    API-->>D: 201 Created
    
    Note over P: Le prestataire reçoit une notification (hors périmètre G4)
    
    P->>API: POST /api/avis/987/reponse/ (reponse="Merci pour votre confiance !")
    API->>DB: Vérifier : P est le prestataire de 123 ?
    DB-->>API: Oui.
    API->>DB: INSERT INTO reponse_avis
    DB-->>API: Réponse créée
    API-->>P: 201 Created
```

## 2.3 Conception MERISE (Entité-Relation)

L'architecture du Modèle Logique de Données (MLD) pour le Groupe 4 est pensée en extension des entités cœurs `Commande`, `Prestataire` et `Utilisateur`.

### Diagramme de Classes des Données (MLD)

```mermaid
erDiagram
    COMMANDE ||--o| AVIS : "recoit (1 max)"
    UTILISATEUR ||--o{ AVIS : "donne / recoit"
    PRESTATAIRE ||--o| STATISTIQUES_PRESTATAIRE : "possede"
    
    AVIS ||--o| REPONSE_AVIS : "dispose de"
    AVIS ||--o{ SIGNALEMENT : "fait l'objet de"
    UTILISATEUR ||--o{ SIGNALEMENT : "declare / traite"
    
    AVIS {
        UUID id_avis PK
        UUID id_commande FK
        UUID id_auteur FK
        UUID id_cible FK
        Int note "1 à 5"
        Text commentaire
        Boolean est_verifie
        DateTime created_at
    }
    
    REPONSE_AVIS {
        UUID id_reponse PK
        UUID id_avis FK, UK
        UUID id_prestataire FK
        Text reponse
    }
    
    SIGNALEMENT {
        UUID id_signalement PK
        UUID id_avis FK
        UUID id_signaleur FK
        String motif "spam, insulte..."
        String statut "en_attente, traite"
        UUID traite_par FK
    }
    
    STATISTIQUES_PRESTATAIRE {
        UUID id_stat PK
        UUID id_prestataire FK, UK
        Decimal note_moyenne
        Int total_avis
        Int note_1_5 "Répartitions"
    }
```

### Contraintes Implémentées (DB Layer)
- **Check (AVIS) :** La `note` est bloquée nativement au niveau de la base entre 1 et 5 inclusivement (`>= 1` et `<= 5`).
- **UniqueConstraint (AVIS) :** Combinaison `(id_commande, id_auteur)` pour certifier une évaluation stricte unique par acte d'achat.
- **OneToOne (REPONSE_AVIS) :** La table garantit la cardinalité maximum de 1 réponse formelle par prestataire par avis (`UNIQUE id_avis`).
