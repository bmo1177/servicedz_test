from django.urls import path
from .views import SearchServiceAPIView, SearchProviderAPIView, AutocompleteAPIView
from .views import SearchCategoryAPIView, SearchCommuneAPIView

urlpatterns = [
    path('services/', SearchServiceAPIView.as_view(), name='search-services'),
    path('providers/', SearchProviderAPIView.as_view(), name='search-providers'),
    path('autocomplete/', AutocompleteAPIView.as_view(), name='search-autocomplete'),
    path('categories/', SearchCategoryAPIView.as_view(), name='search-categories'),
    path('communes/', SearchCommuneAPIView.as_view(), name='search-communes'),
]
