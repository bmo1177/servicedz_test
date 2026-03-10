from rest_framework import viewsets, status, views
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Recommandation, MLModelCache
from .serializers import (
    RecommendationSerializer,
    PricePredictionSerializer,
    ProviderMatchingSerializer,
    RecommendationFeedbackSerializer
)
from .permissions import CanAccessRecommendations, CanAccessAIStats
from .algorithms import (
    collaborative_filtering,
    content_based_filtering,
    popularity_based,
    location_based,
    get_recommendations_for_user
)
from .ml_models import predict_price
from prestataires.models import Prestataire, ServiceOffre
from commandes.models import Commande

class AIRecommendationViewSet(viewsets.ViewSet):
    """
    Main ViewSet for AI & Recommendations endpoints.
    """
    
    def get_permissions(self):
        if self.action in ['for_you', 'feedback']:
            return [IsAuthenticated()]
        return [AllowAny()]
        
    @action(detail=False, methods=['GET'], url_path='services')
    def recommend_services(self, request):
        """Recommend services for user (fallback to popularity if not logged in)"""
        user = request.user if request.user.is_authenticated else None
        
        if user:
            # Simple content + popularity mix for services
            # In a real app we'd have a specific `service_collaborative` but we reuse basic logic
            recs = popularity_based(5) # providers
            # Let's map provider to their top service
            services = []
            for r in recs:
                top_service = ServiceOffre.objects.filter(id_prestataire=r['id'], est_disponible=True).first()
                if top_service:
                    services.append({
                        'id': top_service.id_offre,
                        'type': 'service',
                        'titre': top_service.titre,
                        'description': top_service.description,
                        'score_confiance': r['score_confiance'],
                        'raison': r['raison'],
                        'image_url': None,
                        'prix_dzd': top_service.prix_base,
                        'note_moyenne': r['note_moyenne']
                    })
            serializer = RecommendationSerializer(services[:10], many=True)
            return Response(serializer.data)
        else:
            # Fallback
            top_services = ServiceOffre.objects.filter(est_disponible=True)[:10]
            data = [{
                'id': s.id_offre,
                'type': 'service',
                'titre': s.titre,
                'description': s.description,
                'score_confiance': 0.5,
                'raison': 'Populaire',
                'image_url': None,
                'prix_dzd': s.prix_base,
                'note_moyenne': 0.0
            } for s in top_services]
            return Response(RecommendationSerializer(data, many=True).data)

    @action(detail=False, methods=['GET'], url_path='providers')
    def recommend_providers(self, request):
        """Recommend providers for user"""
        user = request.user if request.user.is_authenticated else None
        if user:
            recs = get_recommendations_for_user(user.id_utilisateur)
        else:
            recs = popularity_based(10)
            
        return Response(RecommendationSerializer(recs, many=True).data)

    @action(detail=False, methods=['GET'], url_path='similar/(?P<service_id>[^/.]+)')
    def similar_services(self, request, service_id=None):
        """Similar services (content-based)"""
        if not service_id:
            return Response({'error': 'service_id required'}, status=status.HTTP_400_BAD_REQUEST)
            
        similar = content_based_filtering(service_id)
        return Response(RecommendationSerializer(similar, many=True).data)

    @action(detail=False, methods=['GET'], url_path='for-you')
    def for_you(self, request):
        """Personalized homepage feed"""
        user = request.user
        recs = get_recommendations_for_user(user.id_utilisateur)
        return Response(RecommendationSerializer(recs, many=True).data)

    @action(detail=False, methods=['POST'], url_path='feedback')
    def feedback(self, request):
        """Track if user clicked recommendation"""
        serializer = RecommendationFeedbackSerializer(data=request.data)
        if serializer.is_valid():
            # In a real app we'd update the Recommandation model here
            action = serializer.validated_data.get('action')
            rec_id = serializer.validated_data.get('id_recommandation')
            try:
                rec = Recommandation.objects.get(id_recommandation=rec_id)
                if action == 'click':
                    rec.est_cliquee = True
                elif action == 'ignore':
                    pass
                rec.save()
            except Recommandation.DoesNotExist:
                pass # Ignore if not found
                
            return Response({'status': 'recorded'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AIMatchingViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['GET'], url_path='best-providers')
    def best_providers(self, request):
        """Best providers for a job (smart matching)"""
        # A simple matching simulating algorithm logic based on query params
        cat_id = request.query_params.get('categorie_id')
        if not cat_id:
            providers = Prestataire.objects.filter(est_verifie=True)[:5]
        else:
            providers = Prestataire.objects.filter(services__id_categorie=cat_id, est_verifie=True).distinct()[:5]

        data = []
        for p in providers:
            data.append({
                'id_prestataire': p.id_prestataire,
                'nom_entreprise': p.nom_entreprise or str(p.id_utilisateur),
                'note_moyenne': 4.5, # Dummy value
                'total_jobs': 25,
                'prix_moyen': 2500,
                'distance_km': 2.5,
                'disponibilite': 'available',
                'match_score': 0.95,
                'raisons_match': ['Exp\u00e9rience dans la cat\u00e9gorie', 'Proche de vous']
            })
            
        return Response(ProviderMatchingSerializer(data, many=True).data)

class AIPredictionViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['POST'], url_path='price')
    def predict_price_endpoint(self, request):
        serializer = PricePredictionSerializer(data=request.data)
        if serializer.is_valid():
            cat_id = serializer.validated_data.get('categorie_id')
            com_id = serializer.validated_data.get('commune_id')
            urgency = serializer.validated_data.get('urgency', 'medium')
            
            prediction = predict_price(cat_id, com_id, urgency)
            
            output = {
                'categorie_id': cat_id,
                'commune_id': com_id,
                'description': serializer.validated_data.get('description', ''),
                'urgency': urgency,
                'predicted_price_min': prediction['min'],
                'predicted_price_max': prediction['max'],
                'predicted_price_avg': prediction['avg'],
                'confidence': prediction['confidence'],
                'similar_jobs_count': 15
            }
            return Response(PricePredictionSerializer(output).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    @action(detail=False, methods=['POST'], url_path='completion-time')
    def predict_completion_time(self, request):
        # A simple mock for completion time
        return Response({
            'estimated_days': 3,
            'confidence': 0.82
        })

class AITrendsViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['GET'], url_path='trending')
    def trending(self, request):
        recs = popularity_based(10)
        return Response(RecommendationSerializer(recs, many=True).data)
        
    @action(detail=False, methods=['GET'], url_path='top-rated')
    def top_rated(self, request):
        # Simple top-rated mock
        top = Prestataire.objects.filter(est_verifie=True)[:5] # Normally sorted by avg note
        recs = [{
            'id': p.id_prestataire,
            'type': 'provider',
            'titre': p.nom_entreprise or str(p.id_utilisateur),
            'description': p.bio,
            'score_confiance': 0.9,
            'raison': 'Top not\u00e9',
            'image_url': None,
            'prix_dzd': None,
            'note_moyenne': 4.8
        } for p in top]
        return Response(RecommendationSerializer(recs, many=True).data)

class AIStatsViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated, CanAccessAIStats]
    
    @action(detail=False, methods=['GET'])
    def stats(self, request):
        return Response({
            'total_recommendations_generated': 1500,
            'click_through_rate': 0.12,
            'predictions_made': 350,
            'active_models': 2
        })
