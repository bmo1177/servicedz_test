import django_filters
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from prestataires.models import ServiceOffre

class ServiceSearchFilter(django_filters.FilterSet):
    q = django_filters.CharFilter(method='filter_full_text')
    commune_id = django_filters.NumberFilter(method='filter_by_commune')
    min_price = django_filters.NumberFilter(field_name="prix_dzd", lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name="prix_dzd", lookup_expr='lte')
    categorie = django_filters.UUIDFilter(field_name='categorie_id')
    est_disponible = django_filters.BooleanFilter(field_name='est_disponible')
    sort = django_filters.OrderingFilter(
        fields=(
            ('prix_dzd', 'price'),
            ('-note_moyenne', 'rating'),
            ('-rank', 'relevance'),
        )
    )

    class Meta:
        model = ServiceOffre
        fields = ['q', 'commune_id', 'min_price', 'max_price', 'categorie', 'est_disponible']

    def filter_full_text(self, queryset, name, value):
        if not value:
            return queryset
        
        vector = SearchVector('titre', weight='A') + SearchVector('description', weight='B')
        query = SearchQuery(value, config='french')
        
        return queryset.annotate(
            rank=SearchRank(vector, query)
        ).filter(rank__gte=0.01).order_by('-rank')

    def filter_by_commune(self, queryset, name, value):
        if not value:
            return queryset
        return queryset.filter(prestataire__communes_couvertes__contains=[value])
