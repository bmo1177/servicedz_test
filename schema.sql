-- ============================================================================
-- SMART LOCAL PLATFORM — Groupe 1 (Core Auth)
-- Base de données: tiaret_db | PostgreSQL 17
-- Django 6.0.3 + DRF + SimpleJWT
-- Généré le: 6 Mars 2026
-- ============================================================================

-- ============================================================================
-- 1. TYPE ENUM POUR LES RÔLES
-- ============================================================================
CREATE TYPE role_type AS ENUM ('admin', 'contractor', 'customer');

-- ============================================================================
-- 2. LOCALISATION (Wilaya & Commune)
-- ============================================================================
CREATE TABLE wilaya (
    id SERIAL PRIMARY KEY,
    code VARCHAR(10) NOT NULL,                   -- '14' pour Tiaret
    nom_ar VARCHAR(100) NOT NULL,
    nom_fr VARCHAR(100) NOT NULL
);

CREATE TABLE commune (
    id SERIAL PRIMARY KEY,
    code VARCHAR(10) NOT NULL,
    nom_ar VARCHAR(100) NOT NULL,
    nom_fr VARCHAR(100) NOT NULL,
    id_wilaya INTEGER NOT NULL REFERENCES wilaya(id) DEFERRABLE INITIALLY DEFERRED
);

CREATE INDEX commune_id_wilaya ON commune USING btree (id_wilaya);

-- ============================================================================
-- 3. UTILISATEUR (Custom User — AbstractBaseUser + PermissionsMixin)
--    USERNAME_FIELD = 'email'  |  PK = UUID
--    Rôle géré via ENUM (role_type) au lieu d'une table séparée
-- ============================================================================
CREATE TABLE utilisateur (
    password VARCHAR(128) NOT NULL,              -- Django hashed password
    last_login TIMESTAMP WITH TIME ZONE,

    id_utilisateur UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    telephone VARCHAR(20),
    avatar_url VARCHAR(500),

    -- Rôle (ENUM)
    role role_type NOT NULL DEFAULT 'customer',

    -- Flags
    est_actif BOOLEAN NOT NULL DEFAULT true,
    est_staff BOOLEAN NOT NULL DEFAULT false,
    est_superuser BOOLEAN NOT NULL DEFAULT false,

    -- Dates
    date_inscription TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX utilisateur_email_like ON utilisateur USING btree (email varchar_pattern_ops);

-- Django PermissionsMixin M2M tables
CREATE TABLE utilisateur_groups (
    id BIGSERIAL PRIMARY KEY,
    utilisateur_id UUID NOT NULL REFERENCES utilisateur(id_utilisateur) DEFERRABLE INITIALLY DEFERRED,
    group_id INTEGER NOT NULL REFERENCES auth_group(id) DEFERRABLE INITIALLY DEFERRED,
    UNIQUE (utilisateur_id, group_id)
);

CREATE TABLE utilisateur_user_permissions (
    id BIGSERIAL PRIMARY KEY,
    utilisateur_id UUID NOT NULL REFERENCES utilisateur(id_utilisateur) DEFERRABLE INITIALLY DEFERRED,
    permission_id INTEGER NOT NULL REFERENCES auth_permission(id) DEFERRABLE INITIALLY DEFERRED,
    UNIQUE (utilisateur_id, permission_id)
);

-- ============================================================================
-- 4. PROFIL (OneToOne → Utilisateur)
-- ============================================================================
CREATE TABLE profil (
    id_profil UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    bio TEXT,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_commune INTEGER REFERENCES commune(id) DEFERRABLE INITIALLY DEFERRED,
    id_utilisateur UUID UNIQUE NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED
);

CREATE INDEX profil_id_commune ON profil USING btree (id_commune);

-- ============================================================================
-- 5. HISTORIQUE CONNEXION (Audit)
-- ============================================================================
CREATE TABLE historique_connexion (
    id_historique UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ip_adresse INET NOT NULL,
    succes BOOLEAN NOT NULL,
    "timestamp" TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_utilisateur UUID REFERENCES utilisateur(id_utilisateur) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED
);

CREATE INDEX historique_connexion_id_utilisateur ON historique_connexion USING btree (id_utilisateur);

-- ============================================================================
-- 6. TOKEN RÉINITIALISATION MOT DE PASSE
-- ============================================================================
CREATE TABLE token_reinitialisation_mdp (
    id_token UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    token UUID UNIQUE NOT NULL DEFAULT gen_random_uuid(),
    expire_le TIMESTAMP WITH TIME ZONE NOT NULL,
    est_utilise BOOLEAN NOT NULL DEFAULT false,
    id_utilisateur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED
);

CREATE INDEX token_reinitialisation_mdp_id_utilisateur ON token_reinitialisation_mdp USING btree (id_utilisateur);


-- ============================================================================
-- ============================================================================
--                         DONNÉES INITIALES (SEED)
-- ============================================================================
-- ============================================================================

-- ─── Wilaya Tiaret (14) ───
INSERT INTO wilaya (id, code, nom_ar, nom_fr) VALUES
    (1, '14', 'تيارت', 'Tiaret');

SELECT setval('wilaya_id_seq', 1, true);

-- ─── Communes ───
INSERT INTO commune (id, code, nom_ar, nom_fr, id_wilaya) VALUES
    (1, '1401', 'تيارت', 'Tiaret Centre', 1),
    (2, '1402', 'سوقر',  'Sougueur',      1),
    (3, '1403', 'فرندة', 'Frenda',        1);

SELECT setval('commune_id_seq', 3, true);

-- ─── Superuser Admin ───
-- Email: admin@tiaret.dz  |  Mot de passe: admin123 (hashé par Django)
INSERT INTO utilisateur (
    id_utilisateur, email, password, nom, prenom,
    role, est_actif, est_staff, est_superuser, date_inscription
) VALUES (
    '9e13d17a-fff4-47ef-ab0f-2ba7233fc6ce',
    'admin@tiaret.dz',
    'pbkdf2_sha256$1200000$9kBdszwWVE736Xsw3l7Txx$Aa9PUzw5CVB6ir00Au2jzEFHnet41EWFlshAX57Zt5c=',
    'Admin', 'Système',
    'admin', true, true, true,
    '2026-03-05 08:24:06.855276+01'
);

-- ─── Profil admin (vide) ───
INSERT INTO profil (id_profil, id_utilisateur, created_at) VALUES (
    '92d89de7-3382-4d27-b0c2-21776ab5386e',
    '9e13d17a-fff4-47ef-ab0f-2ba7233fc6ce',
    '2026-03-05 08:24:07.038745+01'
);


-- ============================================================================
-- ============================================================================
--              GROUPE 2 : PRESTATAIRE (Service Provider)
-- ============================================================================
-- ============================================================================

-- ============================================================================
-- 7. CATÉGORIE DE SERVICE
-- ============================================================================
CREATE TABLE categorie_service (
    id_categorie UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nom_fr VARCHAR(100) NOT NULL,
    nom_ar VARCHAR(100) NOT NULL,
    nom_en VARCHAR(100) NOT NULL,
    icone VARCHAR(50) NOT NULL DEFAULT 'wrench',
    est_actif BOOLEAN NOT NULL DEFAULT true
);

-- ============================================================================
-- 8. PRESTATAIRE (Profil Étendu)
-- ============================================================================
CREATE TABLE prestataire (
    id_prestataire UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_utilisateur UUID UNIQUE NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    nom_entreprise VARCHAR(200),
    description TEXT,
    experience_annees INTEGER NOT NULL DEFAULT 0,
    est_verifie BOOLEAN NOT NULL DEFAULT false,
    taux_reponse_minutes INTEGER,
    certifications TEXT[] DEFAULT '{}',
    communes_couvertes INTEGER[] DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX prestataire_id_utilisateur ON prestataire USING btree (id_utilisateur);
CREATE INDEX prestataire_est_verifie ON prestataire USING btree (est_verifie);

-- ============================================================================
-- 9. SERVICE OFFRE (Services proposés)
-- ============================================================================
CREATE TABLE service_offre (
    id_offre UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_prestataire UUID NOT NULL REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_categorie UUID NOT NULL REFERENCES categorie_service(id_categorie) DEFERRABLE INITIALLY DEFERRED,
    titre VARCHAR(200) NOT NULL,
    description TEXT,
    prix_dzd INTEGER NOT NULL,
    duree_estimee_minutes INTEGER,
    est_disponible BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX service_offre_id_prestataire ON service_offre USING btree (id_prestataire);
CREATE INDEX service_offre_id_categorie ON service_offre USING btree (id_categorie);
CREATE INDEX service_offre_est_disponible ON service_offre USING btree (est_disponible);

-- ============================================================================
-- 10. DISPONIBILITÉ
-- ============================================================================
CREATE TABLE disponibilite (
    id_dispo UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_prestataire UUID NOT NULL REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    jour_semaine INTEGER NOT NULL CHECK (jour_semaine BETWEEN 0 AND 6),
    heure_debut TIME NOT NULL,
    heure_fin TIME NOT NULL,
    est_disponible BOOLEAN NOT NULL DEFAULT true
);

CREATE INDEX disponibilite_id_prestataire ON disponibilite USING btree (id_prestataire);

-- ============================================================================
-- 11. DOCUMENT PRESTATAIRE (Vérification)
-- ============================================================================
CREATE TABLE document_prestataire (
    id_document UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_prestataire UUID NOT NULL REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    type_document VARCHAR(50) NOT NULL,
    fichier_url VARCHAR(500) NOT NULL,
    est_verifie BOOLEAN NOT NULL DEFAULT false,
    date_upload TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX document_prestataire_id_prestataire ON document_prestataire USING btree (id_prestataire);


-- ============================================================================
-- ============================================================================
--              GROUPE 3 : DEMANDEUR + COMMANDES
-- ============================================================================
-- ============================================================================

-- ============================================================================
-- 12. DEMANDEUR (Profil Étendu Client)
-- ============================================================================
CREATE TABLE demandeur (
    id_demandeur UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_utilisateur UUID UNIQUE NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    communes_favoris INTEGER[] DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX demandeur_id_utilisateur ON demandeur USING btree (id_utilisateur);

-- ============================================================================
-- 13. COMMANDE (Demande de service)
-- ============================================================================
CREATE TABLE commande (
    id_commande UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_demandeur UUID NOT NULL REFERENCES demandeur(id_demandeur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_prestataire UUID REFERENCES prestataire(id_prestataire) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED,
    id_categorie UUID REFERENCES categorie_service(id_categorie) DEFERRABLE INITIALLY DEFERRED,
    id_commune INTEGER REFERENCES commune(id) DEFERRABLE INITIALLY DEFERRED,
    titre VARCHAR(200) NOT NULL,
    description TEXT,
    statut VARCHAR(50) NOT NULL DEFAULT 'demandee',
    budget_dzd INTEGER,
    adresse_detaillee TEXT,
    date_souhaitee DATE,
    heure_souhaitee TIME,
    photos TEXT[] DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX commande_id_demandeur ON commande USING btree (id_demandeur);
CREATE INDEX commande_id_prestataire ON commande USING btree (id_prestataire);
CREATE INDEX commande_statut ON commande USING btree (statut);
CREATE INDEX commande_created_at ON commande USING btree (created_at DESC);

-- ============================================================================
-- 14. PROPOSITION (Offres de prestataires)
-- ============================================================================
CREATE TABLE proposition (
    id_proposition UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_commande UUID NOT NULL REFERENCES commande(id_commande) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_prestataire UUID NOT NULL REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    prix_propose_dzd INTEGER NOT NULL,
    message TEXT,
    statut VARCHAR(50) NOT NULL DEFAULT 'en_attente',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (id_commande, id_prestataire)
);

CREATE INDEX proposition_id_commande ON proposition USING btree (id_commande);
CREATE INDEX proposition_id_prestataire ON proposition USING btree (id_prestataire);

-- ============================================================================
-- 15. SUIVI COMMANDE (Timeline)
-- ============================================================================
CREATE TABLE suivi_commande (
    id_suivi UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_commande UUID NOT NULL REFERENCES commande(id_commande) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    statut VARCHAR(50) NOT NULL,
    commentaire TEXT,
    date_heure TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    par_utilisateur UUID REFERENCES utilisateur(id_utilisateur) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED
);

CREATE INDEX suivi_commande_id_commande ON suivi_commande USING btree (id_commande);

-- ============================================================================
-- 16. FAVORIS
-- ============================================================================
CREATE TABLE favoris (
    id_favoris UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_demandeur UUID NOT NULL REFERENCES demandeur(id_demandeur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_prestataire UUID REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_service UUID REFERENCES service_offre(id_offre) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_favoris_target CHECK (
        (id_prestataire IS NOT NULL AND id_service IS NULL) OR
        (id_prestataire IS NULL AND id_service IS NOT NULL)
    ),
    UNIQUE (id_demandeur, id_prestataire),
    UNIQUE (id_demandeur, id_service)
);

CREATE INDEX idx_favoris_demandeur on favoris(id_demandeur);


-- ==============================================================================
-- GROUPE 4 : AVIS & FEEDBACK (Reviews)
-- ==============================================================================

-- Table des avis donnés après une commande terminée
CREATE TABLE avis (
    id_avis UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_commande UUID NOT NULL REFERENCES commande(id_commande) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_auteur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_cible UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    note INTEGER NOT NULL CHECK (note >= 1 AND note <= 5),
    commentaire TEXT,
    est_verifie BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (id_commande, id_auteur)
);

CREATE INDEX idx_avis_auteur ON avis(id_auteur);
CREATE INDEX idx_avis_cible ON avis(id_cible);


-- Table des réponses des prestataires aux avis
CREATE TABLE reponse_avis (
    id_reponse UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_avis UUID NOT NULL UNIQUE REFERENCES avis(id_avis) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_prestataire UUID NOT NULL REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    reponse TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);


-- Table de signalement d'avis inappropriés
CREATE TABLE signalement (
    id_signalement UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_avis UUID NOT NULL REFERENCES avis(id_avis) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_signaleur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    motif VARCHAR(50) NOT NULL CHECK (motif IN ('spam', 'inapproprie', 'faux', 'insulte', 'autre')),
    description TEXT,
    statut VARCHAR(50) DEFAULT 'en_attente' CHECK (statut IN ('en_attente', 'traite', 'rejete')),
    traite_par UUID REFERENCES utilisateur(id_utilisateur) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED,
    traite_le TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_signalement_statut ON signalement(statut);


-- Table de statistiques mises en cache pour les prestataires
CREATE TABLE statistiques_prestataire (
    id_stat UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_prestataire UUID NOT NULL UNIQUE REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    note_moyenne DECIMAL(3, 2) DEFAULT 0,
    total_avis INTEGER DEFAULT 0,
    note_5 INTEGER DEFAULT 0,
    note_4 INTEGER DEFAULT 0,
    note_3 INTEGER DEFAULT 0,
    note_2 INTEGER DEFAULT 0,
    note_1 INTEGER DEFAULT 0,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);



-- ==============================================================================
-- GROUPE 5 : MESSAGERIE INTERNE (Chat)
-- ==============================================================================

-- Table des messages
CREATE TABLE message (
    id_message UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_commande UUID NOT NULL REFERENCES commande(id_commande) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_expediteur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_destinataire UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    contenu TEXT NOT NULL,
    type_message VARCHAR(20) NOT NULL DEFAULT 'text' CHECK (type_message IN ('text', 'image', 'file')),
    piece_jointe_url VARCHAR(500),
    est_lu BOOLEAN DEFAULT FALSE,
    date_envoi TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    date_lecture TIMESTAMP WITH TIME ZONE,
    est_supprime BOOLEAN DEFAULT FALSE,
    CONSTRAINT chk_expediteur_diff_destinataire CHECK (id_expediteur != id_destinataire)
);

CREATE INDEX idx_message_commande ON message(id_commande);
CREATE INDEX idx_message_date_envoi ON message(date_envoi);

-- Table des conversations (Cache)
CREATE TABLE conversation (
    id_conversation UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_commande UUID NOT NULL UNIQUE REFERENCES commande(id_commande) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_participant_1 UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_participant_2 UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    dernier_message_id UUID,
    dernier_message_date TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    non_lu_compteur INTEGER DEFAULT 0
);

CREATE INDEX idx_conversation_participant_1 ON conversation(id_participant_1);
CREATE INDEX idx_conversation_participant_2 ON conversation(id_participant_2);

-- Table des signalements de messages
CREATE TABLE signalement_message (
    id_signalement UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_message UUID NOT NULL REFERENCES message(id_message) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_signaleur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    motif VARCHAR(50) NOT NULL CHECK (motif IN ('spam', 'harcelement', 'inapproprie')),
    statut VARCHAR(50) DEFAULT 'en_attente' CHECK (statut IN ('en_attente', 'traite', 'rejete')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_signalement_message_statut ON signalement_message(statut);

-- Table des notifications
CREATE TABLE notification (
    id_notification UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_utilisateur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_message UUID NOT NULL REFERENCES message(id_message) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    type_notification VARCHAR(50) NOT NULL DEFAULT 'nouveau_message' CHECK (type_notification IN ('nouveau_message', 'message_lu')),
    est_lue BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_notification_utilisateur ON notification(id_utilisateur);
CREATE INDEX idx_notification_est_lue ON notification(est_lue);


-- ============================================================================
-- ============================================================================
--              DONNÉES INITIALES — CATÉGORIES DE SERVICES
-- ============================================================================
-- ============================================================================


INSERT INTO categorie_service (id_categorie, nom_fr, nom_ar, nom_en, icone) VALUES
    (gen_random_uuid(), 'Plomberie',        'سباكة',           'Plumbing',         'droplet'),
    (gen_random_uuid(), 'Électricité',      'كهرباء',          'Electrical',       'zap'),
    (gen_random_uuid(), 'Peinture',         'طلاء',            'Painting',         'paintbrush'),
    (gen_random_uuid(), 'Menuiserie',       'نجارة',           'Carpentry',        'hammer'),
    (gen_random_uuid(), 'Climatisation',    'تكييف',           'Air Conditioning', 'thermometer'),
    (gen_random_uuid(), 'Nettoyage',        'تنظيف',           'Cleaning',         'sparkles'),
    (gen_random_uuid(), 'Jardinage',        'بستنة',           'Gardening',        'flower'),
    (gen_random_uuid(), 'Cours à domicile', 'دروس في المنزل',  'Home Tutoring',    'book');

-- ============================================================================
-- ============================================================================
--              GROUPE 11 : IA & RECOMMANDATIONS
-- ============================================================================
-- ============================================================================

-- Table de mise en cache des Inférences Machine Learning
CREATE TABLE ml_model_cache (
    id_cache UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    model_name VARCHAR(100) NOT NULL,
    input_features JSONB NOT NULL,
    prediction_result JSONB NOT NULL,
    confidence_score DECIMAL(5, 4),
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE INDEX idx_ml_model_cache_name_expires ON ml_model_cache(model_name, expires_at);

-- Table de Persistance des Recommandations (Feedback Loop)
CREATE TABLE recommandation (
    id_recommandation UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_utilisateur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_prestataire UUID REFERENCES prestataire(id_prestataire) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_service UUID REFERENCES service_offre(id_offre) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    type_recommandation VARCHAR(50) NOT NULL CHECK (type_recommandation IN ('collaborative', 'content', 'popularity', 'location')),
    score_confiance DECIMAL(5, 4) NOT NULL DEFAULT 0,
    raison TEXT,
    est_affichee BOOLEAN NOT NULL DEFAULT false,
    est_cliquee BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE INDEX idx_reco_user_expires ON recommandation(id_utilisateur, expires_at);
CREATE INDEX idx_reco_score_type ON recommandation(score_confiance DESC, type_recommandation);


-- ============================================================================
-- ============================================================================
--              GROUPE 10 : WHATSAPP & SMS (NOUVEAU)
-- ============================================================================
-- ============================================================================

CREATE TABLE user_whatsapp_preference (
    id_preference UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_utilisateur UUID UNIQUE NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    whatsapp_opted_in BOOLEAN NOT NULL DEFAULT false,
    whatsapp_phone VARCHAR(20),
    phone_verified BOOLEAN NOT NULL DEFAULT false,
    verification_code VARCHAR(6),
    verification_sent_at TIMESTAMP WITH TIME ZONE,
    verified_at TIMESTAMP WITH TIME ZONE,
    preferred_language VARCHAR(10) NOT NULL DEFAULT 'fr',
    notification_types JSONB NOT NULL DEFAULT '[]'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_wa_opted_in ON user_whatsapp_preference(whatsapp_opted_in);

CREATE TABLE whatsapp_template (
    id_template UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    template_name VARCHAR(100) UNIQUE NOT NULL,
    template_language VARCHAR(10) NOT NULL DEFAULT 'fr',
    template_body TEXT NOT NULL,
    template_variables JSONB NOT NULL DEFAULT '[]'::jsonb,
    whatsapp_template_id VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'pending_approval', 'approved', 'rejected')),
    category VARCHAR(50) NOT NULL DEFAULT 'UTILITY',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    approved_at TIMESTAMP WITH TIME ZONE,
    rejected_reason TEXT
);

CREATE INDEX idx_wa_template_name_status ON whatsapp_template(template_name, status);

CREATE TABLE whatsapp_message (
    id_message UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    id_notification UUID REFERENCES notification(id_notification) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED,
    id_utilisateur UUID NOT NULL REFERENCES utilisateur(id_utilisateur) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    id_commande UUID REFERENCES commande(id_commande) ON DELETE SET NULL DEFERRABLE INITIALLY DEFERRED,
    phone_number VARCHAR(20) NOT NULL,
    template_name VARCHAR(100) NOT NULL,
    message_body TEXT,
    whatsapp_message_id VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'sent', 'delivered', 'read', 'failed')),
    error_message TEXT,
    sent_at TIMESTAMP WITH TIME ZONE,
    delivered_at TIMESTAMP WITH TIME ZONE,
    read_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    cost_dzd DECIMAL(10, 2) NOT NULL DEFAULT 0.00
);

CREATE INDEX idx_wa_msg_user_created ON whatsapp_message(id_utilisateur, created_at DESC);
CREATE INDEX idx_wa_msg_commande ON whatsapp_message(id_commande);
CREATE INDEX idx_whatsapp_status ON whatsapp_message(status) WHERE status = 'pending';
