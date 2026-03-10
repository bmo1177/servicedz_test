from django.urls import path
from .views import (
    AIRecommendationViewSet,
    AIMatchingViewSet,
    AIPredictionViewSet,
    AITrendsViewSet,
    AIStatsViewSet
)

urlpatterns = [
    # Recommendations
    path('recommendations/services/', AIRecommendationViewSet.as_view({'get': 'recommend_services'}), name='ai-rec-services'),
    path('recommendations/providers/', AIRecommendationViewSet.as_view({'get': 'recommend_providers'}), name='ai-rec-providers'),
    path('recommendations/similar/<uuid:service_id>/', AIRecommendationViewSet.as_view({'get': 'similar_services'}), name='ai-rec-similar'),
    path('recommendations/for-you/', AIRecommendationViewSet.as_view({'get': 'for_you'}), name='ai-rec-for-you'),
    path('recommendations/feedback/', AIRecommendationViewSet.as_view({'post': 'feedback'}), name='ai-rec-feedback'),
    
    # Matching
    path('matching/best-providers/', AIMatchingViewSet.as_view({'get': 'best_providers'}), name='ai-matching-best'),
    
    # Predictions
    path('predict/price/', AIPredictionViewSet.as_view({'post': 'predict_price_endpoint'}), name='ai-predict-price'),
    path('predict/completion-time/', AIPredictionViewSet.as_view({'post': 'predict_completion_time'}), name='ai-predict-time'),
    
    # Trends
    path('trending/', AITrendsViewSet.as_view({'get': 'trending'}), name='ai-trending'),
    path('top-rated/', AITrendsViewSet.as_view({'get': 'top_rated'}), name='ai-top-rated'),
    
    # Stats
    path('stats/', AIStatsViewSet.as_view({'get': 'stats'}), name='ai-stats'),
]
