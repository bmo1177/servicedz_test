from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Avg, Count
from django.contrib.postgres.search import TrigramSimilarity
from django_filters.rest_framework import DjangoFilterBackend
from prestataires.models import ServiceOffre, Prestataire, CategorieService
from .serializers import SearchServiceSerializer, SearchProviderSerializer, AutocompleteSerializer
from .serializers import SearchCategorySerializer, SearchCommuneSerializer
from .filters import ServiceSearchFilter

class SearchServiceAPIView(generics.ListAPIView):
    """
    GET /api/search/services/?q=plombier&commune_id=3101&min_price=1000
    Recherche avancée avec Full-Text, filtrage par zone Array et agrégation des notes.
    """
    permission_classes = [] # Public
    serializer_class = SearchServiceSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ServiceSearchFilter

    def get_queryset(self):
        # Base : Services disponibles, prestataires verifiés
        qs = ServiceOffre.objects.filter(prestataire__est_verifie=True, est_disponible=True)
        
        # Select_related pour eviter N+1 sur categorie et prestataire
        qs = qs.select_related('prestataire', 'categorie')

        # Agrégation de la moyenne des avis
        # Les notes se trouvent dans la table statistiques_prestataire pour etre optimisees
        qs = qs.annotate(
            note_moyenne=Avg('prestataire__utilisateur__avis_recus__note'),
            nombre_avis=Count('prestataire__utilisateur__avis_recus')
        )
        return qs

class SearchProviderAPIView(generics.ListAPIView):
    """
    GET /api/search/providers/?q=nom+entreprise
    Recherche de prestataires avec Trigram Similarity pour tolerer les fautes.
    Fallback vers les recommandations de popularité si aucun résultat.
    """
    permission_classes = [] # Public
    serializer_class = SearchProviderSerializer

    def get_queryset(self):
        query = self.request.query_params.get('q', '')
        qs = Prestataire.objects.filter(est_verifie=True).select_related('utilisateur')
        
        if query:
            qs = qs.annotate(
                similarity=TrigramSimilarity('nom_entreprise', query)
            ).filter(similarity__gt=0.2).order_by('-similarity')
            
        qs = qs.annotate(
            note_moyenne=Avg('utilisateur__avis_recus__note'),
            nombre_avis=Count('utilisateur__avis_recus')
        )

        return qs
        
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        if not queryset.exists() and request.query_params.get('q'):
            # Fallback vers l'IA (Prestataires Populaires)
            from ai.algorithms import popularity_based
            
            # Recuperer 5 prestataires tendance
            trending_data = popularity_based(limit=5)
            
            # Preparer la reponse fake "SearchProviderSerializer"
            results = []
            for item in trending_data:
                # item a deja la forme du dictionnaire attendu par le frontend, 
                # on ajoute juste le flag est_recommande
                item['est_recommande'] = True
                results.append(item)
                
            return Response(results)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

class AutocompleteAPIView(APIView):
    """
    GET /api/search/autocomplete/?q=elo
    Suggestions rapides.
    """
    permission_classes = []

    def get(self, request):
        query = request.query_params.get('q', '')
        if len(query) < 2:
            return Response([])

        results = []

        # 1. Categories
        categories = CategorieService.objects.annotate(
            similarity=TrigramSimilarity('nom_fr', query)
        ).filter(similarity__gt=0.3).order_by('-similarity')[:3]
        
        for c in categories:
            results.append({"type": "categorie", "id": c.id_categorie, "libelle": c.nom_fr})

        # 2. Services
        services = ServiceOffre.objects.filter(est_disponible=True, prestataire__est_verifie=True).annotate(
             similarity=TrigramSimilarity('titre', query)
        ).filter(similarity__gt=0.3).order_by('-similarity')[:3]

        for s in services:
             results.append({"type": "service", "id": s.id_offre, "libelle": s.titre})

        # 3. Prestataires
        prestataires = Prestataire.objects.filter(est_verifie=True).annotate(
            similarity=TrigramSimilarity('nom_entreprise', query)
        ).filter(similarity__gt=0.3).order_by('-similarity')[:3]

        for p in prestataires:
            results.append({"type": "prestataire", "id": p.id_prestataire, "libelle": p.nom_entreprise or str(p)})

        # Limitation et formatage final via Serializer
        serializer = AutocompleteSerializer(results[:6], many=True)
        return Response(serializer.data)

class SearchCategoryAPIView(generics.ListAPIView):
    """
    GET /api/search/categories/
    Liste des categories avec le nombre de services disponibles.
    """
    permission_classes = []
    serializer_class = SearchCategorySerializer

    def get_queryset(self):
        return CategorieService.objects.filter(est_actif=True).annotate(
            service_count=Count('services')
        ).order_by('-service_count')

class SearchCommuneAPIView(generics.ListAPIView):
    """
    GET /api/search/communes/
    Liste des communes averc le nombre de prestataires associes.
    """
    permission_classes = []
    serializer_class = SearchCommuneSerializer

    def get_queryset(self):
        return Commune.objects.annotate(
            provider_count=Count('profils')
        ).order_by('code')
