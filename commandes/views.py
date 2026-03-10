"""
commandes/views.py
Smart Local Platform — Groupe 3
Vues API: Demandeur, Commande CRUD, Propositions, Statut, Favoris, Recherche
"""

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from drf_spectacular.utils import extend_schema, extend_schema_view

from accounts.permissions import IsCustomer, IsContractor, IsContractorOrAdmin

from prestataires.models import Prestataire, ServiceOffre, CategorieService
from prestataires.serializers import ServiceOffreSerializer

from .models import (
    Demandeur, Commande, Proposition, SuiviCommande, Favoris,
    Avis, ReponseAvis, Signalement, StatistiquesPrestataire,
)
from .serializers import (
    DemandeurReadSerializer,
    DemandeurRegisterSerializer,
    CommandeReadSerializer,
    CommandeCreateSerializer,
    CommandeUpdateSerializer,
    CommandeStatusSerializer,
    PropositionSerializer,
    PropositionCreateSerializer,
    AcceptPropositionSerializer,
    FavorisSerializer,
    AvisCreateSerializer,
    AvisReadSerializer,
    AvisUpdateSerializer,
    ReponseAvisSerializer,
    ReponseAvisCreateSerializer,
    SignalementCreateSerializer,
    SignalementAdminSerializer,
    PrestataireStatsSerializer,
)


# ══════════════════════════════════════════════
# INSCRIPTION DEMANDEUR
# ══════════════════════════════════════════════

class DemandeurRegisterView(generics.CreateAPIView):
    """POST /api/demandeur/register/ — Créer un profil demandeur."""
    serializer_class = DemandeurRegisterSerializer
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        demandeur = serializer.save()
        return Response(
            DemandeurReadSerializer(demandeur).data,
            status=status.HTTP_201_CREATED,
        )


# ══════════════════════════════════════════════
# PROFIL DEMANDEUR (Self)
# ══════════════════════════════════════════════

class DemandeurMeView(APIView):
    """GET /api/demandeur/me/ — Obtenir son profil demandeur."""
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def get(self, request):
        try:
            demandeur = Demandeur.objects.get(utilisateur=request.user)
        except Demandeur.DoesNotExist:
            return Response(
                {"detail": "Profil demandeur non trouvé. Inscrivez-vous d'abord."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(DemandeurReadSerializer(demandeur).data)


# ══════════════════════════════════════════════
# COMMANDES (CRUD par le demandeur)
# ══════════════════════════════════════════════

class CommandeListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/commandes/ — Lister ses commandes (demandeur) ou commandes reçues (prestataire).
    POST /api/commandes/ — Créer une commande (demandeur uniquement).
    """
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CommandeCreateSerializer
        return CommandeReadSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'customer':
            return Commande.objects.filter(
                demandeur__utilisateur=user
            ).select_related('demandeur__utilisateur', 'prestataire__utilisateur', 'categorie', 'commune')
        elif user.role == 'contractor':
            # Prestataires voient les commandes ouvertes (sans prestataire affecté)
            # et les commandes qui leur sont assignées
            return Commande.objects.filter(
                Q(prestataire__utilisateur=user) | Q(statut='demandee')
            ).select_related('demandeur__utilisateur', 'prestataire__utilisateur', 'categorie', 'commune').distinct()
        return Commande.objects.none()

    def create(self, request, *args, **kwargs):
        if request.user.role != 'customer':
            return Response(
                {"detail": "Seuls les demandeurs peuvent créer des commandes."},
                status=status.HTTP_403_FORBIDDEN,
            )
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        commande = serializer.save()
        return Response(
            CommandeReadSerializer(commande).data,
            status=status.HTTP_201_CREATED,
        )


class CommandeDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/commandes/{id}/ — Détails d'une commande.
    PUT    /api/commandes/{id}/ — Modifier une commande (demandeur).
    DELETE /api/commandes/{id}/ — Annuler une commande (demandeur).
    """
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'id_commande'

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return CommandeUpdateSerializer
        return CommandeReadSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'customer':
            return Commande.objects.filter(demandeur__utilisateur=user)
        elif user.role == 'contractor':
            return Commande.objects.filter(
                Q(prestataire__utilisateur=user) | Q(statut='demandee')
            ).distinct()
        return Commande.objects.none()

    def perform_destroy(self, instance):
        """Annuler au lieu de supprimer réellement."""
        instance.statut = 'annulee'
        instance.save()
        SuiviCommande.objects.create(
            commande=instance,
            statut='annulee',
            commentaire='Commande annulée par le demandeur.',
            par_utilisateur=self.request.user,
        )


# ══════════════════════════════════════════════
# PROPOSITIONS (Prestataire soumet une offre)
# ══════════════════════════════════════════════

class PropositionCreateView(generics.CreateAPIView):
    """POST /api/commandes/{id}/propositions/ — Soumettre une proposition."""
    serializer_class = PropositionCreateSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def create(self, request, id_commande):
        try:
            commande = Commande.objects.get(id_commande=id_commande)
        except Commande.DoesNotExist:
            return Response(
                {"detail": "Commande non trouvée."},
                status=status.HTTP_404_NOT_FOUND,
            )

        if commande.statut != 'demandee':
            return Response(
                {"detail": "Cette commande n'accepte plus de propositions."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        prestataire = Prestataire.objects.get(utilisateur=request.user)

        if Proposition.objects.filter(commande=commande, prestataire=prestataire).exists():
            return Response(
                {"detail": "Vous avez déjà soumis une proposition pour cette commande."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        proposition = serializer.save(commande=commande, prestataire=prestataire)

        return Response(
            PropositionSerializer(proposition).data,
            status=status.HTTP_201_CREATED,
        )


# ══════════════════════════════════════════════
# ACCEPTER UNE PROPOSITION
# ══════════════════════════════════════════════

class AcceptPropositionView(APIView):
    """PUT /api/commandes/{id}/accept-proposition/ — Accepter une proposition."""
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def put(self, request, id_commande):
        try:
            commande = Commande.objects.get(
                id_commande=id_commande,
                demandeur__utilisateur=request.user,
            )
        except Commande.DoesNotExist:
            return Response(
                {"detail": "Commande non trouvée."},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = AcceptPropositionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            proposition = Proposition.objects.get(
                id_proposition=serializer.validated_data['id_proposition'],
                commande=commande,
            )
        except Proposition.DoesNotExist:
            return Response(
                {"detail": "Proposition non trouvée pour cette commande."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Accepter cette proposition
        proposition.statut = 'acceptee'
        proposition.save()

        # Refuser les autres propositions
        Proposition.objects.filter(commande=commande).exclude(
            id_proposition=proposition.id_proposition
        ).update(statut='refusee')

        # Mettre à jour la commande
        commande.prestataire = proposition.prestataire
        commande.statut = 'acceptee'
        commande.save()

        # Suivi
        SuiviCommande.objects.create(
            commande=commande,
            statut='acceptee',
            commentaire=f"Proposition de {proposition.prestataire} acceptée ({proposition.prix_propose_dzd} DZD).",
            par_utilisateur=request.user,
        )

        return Response(CommandeReadSerializer(commande).data)


# ══════════════════════════════════════════════
# MISE À JOUR DU STATUT
# ══════════════════════════════════════════════

class CommandeStatusUpdateView(APIView):
    """PUT /api/commandes/{id}/status/ — Mettre à jour le statut d'une commande."""
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request, id_commande):
        try:
            commande = Commande.objects.get(id_commande=id_commande)
        except Commande.DoesNotExist:
            return Response(
                {"detail": "Commande non trouvée."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Vérifier que l'utilisateur est le demandeur ou le prestataire assigné
        user = request.user
        is_demandeur = hasattr(user, 'demandeur_profil') and commande.demandeur.utilisateur == user
        is_prestataire = (
            commande.prestataire
            and hasattr(user, 'prestataire_profil')
            and commande.prestataire.utilisateur == user
        )

        if not (is_demandeur or is_prestataire):
            return Response(
                {"detail": "Vous n'êtes pas autorisé à modifier cette commande."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = CommandeStatusSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        new_status = serializer.validated_data['statut']
        commande.statut = new_status
        commande.save()

        SuiviCommande.objects.create(
            commande=commande,
            statut=new_status,
            commentaire=serializer.validated_data.get('commentaire', ''),
            par_utilisateur=user,
        )

        return Response(CommandeReadSerializer(commande).data)


# ══════════════════════════════════════════════
# RECHERCHE DE SERVICES
# ══════════════════════════════════════════════

class SearchServicesView(generics.ListAPIView):
    """
    GET /api/search/ — Recherche de services (public).
    Paramètres: q, categorie, commune, prix_min, prix_max
    """
    serializer_class = ServiceOffreSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = ServiceOffre.objects.filter(est_disponible=True).select_related(
            'prestataire__utilisateur', 'categorie'
        )

        q = self.request.query_params.get('q')
        if q:
            qs = qs.filter(
                Q(titre__icontains=q) | Q(description__icontains=q)
            )

        categorie = self.request.query_params.get('categorie')
        if categorie:
            qs = qs.filter(categorie__id_categorie=categorie)

        commune = self.request.query_params.get('commune')
        if commune:
            qs = qs.filter(prestataire__communes_couvertes__contains=[int(commune)])

        prix_min = self.request.query_params.get('prix_min')
        if prix_min:
            qs = qs.filter(prix_dzd__gte=int(prix_min))

        prix_max = self.request.query_params.get('prix_max')
        if prix_max:
            qs = qs.filter(prix_dzd__lte=int(prix_max))

        return qs


# ══════════════════════════════════════════════
# FAVORIS
# ══════════════════════════════════════════════

class FavorisListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/favoris/ — Lister ses favoris.
    POST /api/favoris/ — Ajouter un favori.
    """
    serializer_class = FavorisSerializer
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def get_queryset(self):
        return Favoris.objects.filter(demandeur__utilisateur=self.request.user)


class FavorisDeleteView(generics.DestroyAPIView):
    """DELETE /api/favoris/{id}/ — Supprimer un favori."""
    serializer_class = FavorisSerializer
    permission_classes = [permissions.IsAuthenticated, IsCustomer]
    lookup_field = 'id_favoris'

    def get_queryset(self):
        return Favoris.objects.filter(demandeur__utilisateur=self.request.user)


# ══════════════════════════════════════════════
# ══════════════════════════════════════════════
#              GROUPE 4 : AVIS & FEEDBACK
# ══════════════════════════════════════════════
# ══════════════════════════════════════════════


# ──────────────────────────────────────────────
# AVIS (Reviews)
# ──────────────────────────────────────────────

from django.db.models import Avg, Count
from .permissions import IsReviewOwner, CanEditReview, CanRespondToReview
from accounts.permissions import IsAdminRole


@extend_schema(tags=['Avis'])
class AvisCreateView(generics.CreateAPIView):
    """POST /api/avis/ — Créer un avis (demandeur vers prestataire, après commande terminée)."""
    serializer_class = AvisCreateSerializer
    permission_classes = [permissions.IsAuthenticated, IsCustomer]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        commande = serializer.validated_data['commande']
        # Déterminer la cible (le prestataire)
        if not commande.prestataire:
            return Response(
                {"detail": "Impossible de donner un avis : aucun prestataire n'est assigné à cette commande."},
                status=status.HTTP_400_BAD_REQUEST
            )
        cible = commande.prestataire.utilisateur

        avis = serializer.save(
            id_auteur=request.user,
            id_cible=cible,
            est_verifie=True  # Vérifié car lié à une commande terminée
        )

        return Response(
            AvisReadSerializer(avis).data,
            status=status.HTTP_201_CREATED
        )


@extend_schema(tags=['Avis'])
class AvisListView(generics.ListAPIView):
    """GET /api/avis/ — Lister les avis donnés ou reçus par l'utilisateur connecté."""
    serializer_class = AvisReadSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Avis.objects.filter(
            Q(id_auteur=user) | Q(id_cible=user)
        ).select_related('id_auteur', 'id_cible', 'commande', 'reponse')


@extend_schema(tags=['Avis'])
class AvisCommandeView(generics.RetrieveAPIView):
    """GET /api/avis/commande/{id}/ — Obtenir l'avis pour une commande spécifique."""
    serializer_class = AvisReadSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'id_commande'

    def get_queryset(self):
        # L'utilisateur doit être soit l'auteur, soit la cible de la commande
        user = self.request.user
        return Avis.objects.filter(
            Q(commande__demandeur__utilisateur=user) |
            Q(commande__prestataire__utilisateur=user)
        )


@extend_schema(tags=['AvisPrestataire'])
class AvisPrestataireView(generics.ListAPIView):
    """GET /api/avis/prestataire/{id}/ — Obtenir tous les avis d'un prestataire (Public)."""
    serializer_class = AvisReadSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        id_prestataire = self.kwargs['id_prestataire']
        return Avis.objects.filter(
            id_cible__prestataire_profil__id_prestataire=id_prestataire,
            est_verifie=True
        ).select_related('id_auteur', 'id_cible', 'reponse')


@extend_schema_view(
    get=extend_schema(tags=['Avis']),
    put=extend_schema(tags=['Avis']),
    patch=extend_schema(tags=['Avis']),
    delete=extend_schema(tags=['Avis'])
)
class AvisDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/avis/{id}/ — Obtenir les détails d'un avis (Public).
    PUT    /api/avis/{id}/ — Modifier son propre avis (dans les 7 jours).
    DELETE /api/avis/{id}/ — Supprimer son propre avis.
    """
    queryset = Avis.objects.all().select_related('id_auteur', 'id_cible', 'reponse')
    lookup_field = 'id_avis'

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return AvisUpdateSerializer
        return AvisReadSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        elif self.request.method in ['PUT', 'PATCH']:
            # Seul l'auteur peut modifier, et seulement dans les 7 jours
            return [permissions.IsAuthenticated(), IsReviewOwner(), CanEditReview()]
        elif self.request.method == 'DELETE':
            # Seul l'auteur (ou un admin potentiellement) peut supprimer
            return [permissions.IsAuthenticated(), IsReviewOwner()]
        return super().get_permissions()


# ──────────────────────────────────────────────
# RÉPONSE AVIS (Prestataire)
# ──────────────────────────────────────────────

@extend_schema_view(
    post=extend_schema(tags=['AvisReponse']),
    put=extend_schema(tags=['AvisReponse'])
)
class ReponseAvisCreateUpdateView(APIView):
    """
    POST /api/avis/{id}/reponse/ — Répondre à un avis (prestataire uniquement).
    PUT  /api/avis/{id}/reponse/ — Modifier sa réponse.
    """
    permission_classes = [permissions.IsAuthenticated, IsContractor, CanRespondToReview]

    def post(self, request, id_avis):
        try:
            avis = Avis.objects.get(id_avis=id_avis)
        except Avis.DoesNotExist:
            return Response({"detail": "Avis non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        # Vérifier la permission au niveau de l'objet
        self.check_object_permissions(request, avis)

        if hasattr(avis, 'reponse'):
            return Response(
                {"detail": "Vous avez déjà répondu à cet avis. Utilisez PUT pour modifier."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = ReponseAvisCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        prestataire = request.user.prestataire_profil
        reponse = serializer.save(avis=avis, prestataire=prestataire)

        return Response(
            ReponseAvisSerializer(reponse).data,
            status=status.HTTP_201_CREATED
        )

    def put(self, request, id_avis):
        try:
            avis = Avis.objects.get(id_avis=id_avis)
        except Avis.DoesNotExist:
            return Response({"detail": "Avis non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        self.check_object_permissions(request, avis)

        if not hasattr(avis, 'reponse'):
            return Response(
                {"detail": "Aucune réponse n'existe pour cet avis. Utilisez POST pour créer."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = ReponseAvisCreateSerializer(avis.reponse, data=request.data)
        serializer.is_valid(raise_exception=True)
        reponse = serializer.save()

        return Response(ReponseAvisSerializer(reponse).data)


# ──────────────────────────────────────────────
# SIGNALEMENT
# ──────────────────────────────────────────────

@extend_schema(tags=['AvisSignalement'])
class SignalementCreateView(generics.CreateAPIView):
    """POST /api/avis/{id}/signaler/ — Signaler un avis inapproprié."""
    serializer_class = SignalementCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, id_avis):
        try:
            avis = Avis.objects.get(id_avis=id_avis)
        except Avis.DoesNotExist:
            return Response({"detail": "Avis non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        # Vérifier s'il n'a pas déjà signalé cet avis
        if Signalement.objects.filter(avis=avis, id_signaleur=request.user).exists():
            return Response(
                {"detail": "Vous avez déjà signalé cet avis."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = self.get_serializer(data=request.data)
        # Injection de l'avis dans les data avant validation
        data = request.data.copy()
        data['avis'] = str(avis.id_avis)
        serializer = self.get_serializer(data=data)
        
        serializer.is_valid(raise_exception=True)
        signalement = serializer.save(id_signaleur=request.user)

        # On retourne une structure simplifiée sans le read serializer complet car c'est côté user
        return Response(
            {"detail": "Signalement enregistré avec succès.", "id_signalement": signalement.id_signalement},
            status=status.HTTP_201_CREATED
        )


@extend_schema(tags=['AvisAdmin'])
class SignalementAdminListView(generics.ListAPIView):
    """GET /api/admin/avis/signalements/ — Lister tous les signalements (Admin uniquement)."""
    serializer_class = SignalementAdminSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]

    def get_queryset(self):
        statut = self.request.query_params.get('statut')
        qs = Signalement.objects.all().select_related(
            'avis', 'id_signaleur', 'traite_par'
        )
        if statut:
            qs = qs.filter(statut=statut)
        return qs


@extend_schema(tags=['AvisAdmin'])
class SignalementAdminProcessView(APIView):
    """PUT /api/admin/avis/signalements/{id}/ — Traiter un signalement (Admin)."""
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]

    def put(self, request, id_signalement):
        try:
            signalement = Signalement.objects.get(id_signalement=id_signalement)
        except Signalement.DoesNotExist:
            return Response({"detail": "Signalement non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        action = request.data.get('action')
        if action not in ['approuver', 'rejeter']:
            return Response(
                {"detail": "L'action doit être 'approuver' ou 'rejeter'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        from django.utils import timezone
        
        if action == 'approuver':
            signalement.statut = 'traite'
            # Par exemple, si approuvé, on cache l'avis (est_verifie = False) ou on le supprime (ici on cache)
            signalement.avis.est_verifie = False
            signalement.avis.save()
        else:
            signalement.statut = 'rejete'

        signalement.traite_par = request.user
        signalement.traite_le = timezone.now()
        signalement.save()

        return Response(SignalementAdminSerializer(signalement).data)


# ──────────────────────────────────────────────
# STATISTIQUES PRESTATAIRE
# ──────────────────────────────────────────────

@extend_schema(tags=['AvisPrestataireStats'])
class PrestataireStatsView(APIView):
    """GET /api/prestataire/{id}/stats/ — Obtenir les statistiques d'avis d'un prestataire (Public)."""
    permission_classes = [permissions.AllowAny]

    def get(self, request, id_prestataire):
        try:
            prestataire = Prestataire.objects.get(id_prestataire=id_prestataire)
        except Prestataire.DoesNotExist:
            return Response({"detail": "Prestataire non trouvé."}, status=status.HTTP_404_NOT_FOUND)

        # Calculer les statistiques en temps réel avec une seule requête d'agrégation
        stats = Avis.objects.filter(
            id_cible=prestataire.utilisateur,
            est_verifie=True
        ).aggregate(
            note_moyenne=Avg('note'),
            total_avis=Count('id_avis'),
            note_5=Count('id_avis', filter=Q(note=5)),
            note_4=Count('id_avis', filter=Q(note=4)),
            note_3=Count('id_avis', filter=Q(note=3)),
            note_2=Count('id_avis', filter=Q(note=2)),
            note_1=Count('id_avis', filter=Q(note=1)),
        )

        total = stats['total_avis'] or 0
        moyenne = round(stats['note_moyenne'] or 0, 2)

        data = {
            "id_prestataire": str(prestataire.id_prestataire),
            "note_moyenne": moyenne,
            "total_avis": total,
            "repartition_notes": {
                "5": stats['note_5'],
                "4": stats['note_4'],
                "3": stats['note_3'],
                "2": stats['note_2'],
                "1": stats['note_1'],
            }
        }

        # Optionnel : Mettre à jour la table de cache StatistiquesPrestataire si on l'utilise
        # depuis la vue pour éviter les requêtes complexes à chaque fois.
        from django.db.models import update_or_create
        StatistiquesPrestataire.objects.update_or_create(
            prestataire=prestataire,
            defaults={
                'note_moyenne': moyenne,
                'total_avis': total,
                'note_5': stats['note_5'],
                'note_4': stats['note_4'],
                'note_3': stats['note_3'],
                'note_2': stats['note_2'],
                'note_1': stats['note_1'],
            }
        )
        
        return Response(data)
