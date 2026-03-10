"""
prestataires/views.py
Smart Local Platform — Groupe 2
Vues API: Prestataire CRUD, Service CRUD, Disponibilité, Vérification, Admin
"""

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.permissions import IsContractor, IsAdminRole, IsContractorOrAdmin

from .models import (
    CategorieService,
    Prestataire,
    ServiceOffre,
    Disponibilite,
    DocumentPrestataire,
)
from .serializers import (
    CategorieServiceSerializer,
    PrestaireReadSerializer,
    PrestataireRegisterSerializer,
    PrestataireUpdateSerializer,
    ServiceOffreSerializer,
    DisponibiliteSerializer,
    DocumentPrestataireSerializer,
    PrestataireVerifySerializer,
)


# ══════════════════════════════════════════════
# CATÉGORIES DE SERVICE (Lecture publique)
# ══════════════════════════════════════════════

class CategorieServiceListView(generics.ListAPIView):
    """GET /api/prestataire/categories/ — Lister les catégories actives."""
    queryset = CategorieService.objects.filter(est_actif=True)
    serializer_class = CategorieServiceSerializer
    permission_classes = [permissions.AllowAny]


# ══════════════════════════════════════════════
# INSCRIPTION PRESTATAIRE
# ══════════════════════════════════════════════

class PrestataireRegisterView(generics.CreateAPIView):
    """POST /api/prestataire/register/ — Créer un profil prestataire."""
    serializer_class = PrestataireRegisterSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        prestataire = serializer.save()
        return Response(
            PrestaireReadSerializer(prestataire).data,
            status=status.HTTP_201_CREATED,
        )


# ══════════════════════════════════════════════
# PROFIL PRESTATAIRE (Self)
# ══════════════════════════════════════════════

class PrestataireMeView(APIView):
    """
    GET  /api/prestataire/me/ — Obtenir son propre profil prestataire.
    PUT  /api/prestataire/me/ — Mettre à jour son profil prestataire.
    """
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def get(self, request):
        try:
            prestataire = Prestataire.objects.get(utilisateur=request.user)
        except Prestataire.DoesNotExist:
            return Response(
                {"detail": "Profil prestataire non trouvé. Inscrivez-vous d'abord."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(PrestaireReadSerializer(prestataire).data)

    def put(self, request):
        try:
            prestataire = Prestataire.objects.get(utilisateur=request.user)
        except Prestataire.DoesNotExist:
            return Response(
                {"detail": "Profil prestataire non trouvé."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PrestataireUpdateSerializer(
            prestataire, data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(PrestaireReadSerializer(prestataire).data)


# ══════════════════════════════════════════════
# SERVICES (CRUD par le prestataire)
# ══════════════════════════════════════════════

class ServiceOffreListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/prestataire/services/ — Lister ses propres services.
    POST /api/prestataire/services/ — Ajouter un service.
    """
    serializer_class = ServiceOffreSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def get_queryset(self):
        return ServiceOffre.objects.filter(
            prestataire__utilisateur=self.request.user
        ).select_related('categorie')


class ServiceOffreDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/prestataire/services/{id}/ — Détails d'un service.
    PUT    /api/prestataire/services/{id}/ — Modifier un service.
    DELETE /api/prestataire/services/{id}/ — Supprimer un service.
    """
    serializer_class = ServiceOffreSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]
    lookup_field = 'id_offre'

    def get_queryset(self):
        return ServiceOffre.objects.filter(
            prestataire__utilisateur=self.request.user
        )


# ══════════════════════════════════════════════
# DISPONIBILITÉ
# ══════════════════════════════════════════════

class DisponibiliteListView(generics.ListAPIView):
    """GET /api/prestataire/availability/ — Voir ses disponibilités."""
    serializer_class = DisponibiliteSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def get_queryset(self):
        return Disponibilite.objects.filter(
            prestataire__utilisateur=self.request.user
        ).order_by('jour_semaine', 'heure_debut')


class DisponibiliteSetView(APIView):
    """
    PUT /api/prestataire/availability/ — Définir/remplacer ses disponibilités.
    Accepte une liste de créneaux. Remplace tous les créneaux existants.
    """
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def put(self, request):
        try:
            prestataire = Prestataire.objects.get(utilisateur=request.user)
        except Prestataire.DoesNotExist:
            return Response(
                {"detail": "Profil prestataire non trouvé."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Supprimer les anciens créneaux
        Disponibilite.objects.filter(prestataire=prestataire).delete()

        # Créer les nouveaux créneaux
        slots = request.data if isinstance(request.data, list) else [request.data]
        created = []
        for slot_data in slots:
            serializer = DisponibiliteSerializer(data=slot_data)
            serializer.is_valid(raise_exception=True)
            dispo = Disponibilite.objects.create(
                prestataire=prestataire,
                jour_semaine=serializer.validated_data['jour_semaine'],
                heure_debut=serializer.validated_data['heure_debut'],
                heure_fin=serializer.validated_data['heure_fin'],
                est_disponible=serializer.validated_data.get('est_disponible', True),
            )
            created.append(dispo)

        return Response(
            DisponibiliteSerializer(created, many=True).data,
            status=status.HTTP_200_OK,
        )


# ══════════════════════════════════════════════
# DOCUMENTS (Upload pour vérification)
# ══════════════════════════════════════════════

class DocumentPrestataireListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/prestataire/documents/ — Voir ses documents.
    POST /api/prestataire/documents/ — Soumettre un document.
    """
    serializer_class = DocumentPrestataireSerializer
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def get_queryset(self):
        return DocumentPrestataire.objects.filter(
            prestataire__utilisateur=self.request.user
        )

    def perform_create(self, serializer):
        prestataire = Prestataire.objects.get(utilisateur=self.request.user)
        serializer.save(prestataire=prestataire)


# ══════════════════════════════════════════════
# STATUT DE VÉRIFICATION
# ══════════════════════════════════════════════

class VerificationStatusView(APIView):
    """GET /api/prestataire/verif-status/ — Vérifier le statut de vérification."""
    permission_classes = [permissions.IsAuthenticated, IsContractor]

    def get(self, request):
        try:
            prestataire = Prestataire.objects.get(utilisateur=request.user)
        except Prestataire.DoesNotExist:
            return Response(
                {"detail": "Profil prestataire non trouvé."},
                status=status.HTTP_404_NOT_FOUND,
            )

        documents = DocumentPrestataire.objects.filter(prestataire=prestataire)
        return Response({
            "est_verifie": prestataire.est_verifie,
            "documents_soumis": documents.count(),
            "documents_verifies": documents.filter(est_verifie=True).count(),
        })


# ══════════════════════════════════════════════
# ADMIN — Gestion des prestataires
# ══════════════════════════════════════════════

class AdminPrestaireListView(generics.ListAPIView):
    """GET /api/admin/prestataires/ — Lister tous les prestataires (admin)."""
    queryset = Prestataire.objects.all().select_related('utilisateur')
    serializer_class = PrestaireReadSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]


class AdminPrestataireVerifyView(generics.UpdateAPIView):
    """PUT /api/admin/prestataires/{id}/verify/ — Vérifier un prestataire (admin)."""
    queryset = Prestataire.objects.all()
    serializer_class = PrestataireVerifySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    lookup_field = 'id_prestataire'

    def update(self, request, *args, **kwargs):
        prestataire = self.get_object()
        serializer = self.get_serializer(prestataire, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(PrestaireReadSerializer(prestataire).data)
