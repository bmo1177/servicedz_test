from rest_framework import serializers

class RecommendationSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    type = serializers.CharField()  # 'service', 'provider'
    titre = serializers.CharField()
    description = serializers.CharField(allow_null=True)
    score_confiance = serializers.DecimalField(max_digits=5, decimal_places=4, allow_null=True)
    raison = serializers.CharField(allow_null=True)
    image_url = serializers.CharField(allow_null=True)
    prix_dzd = serializers.IntegerField(allow_null=True)
    note_moyenne = serializers.DecimalField(max_digits=5, decimal_places=2, allow_null=True)

class PricePredictionSerializer(serializers.Serializer):
    categorie_id = serializers.UUIDField()
    commune_id = serializers.IntegerField()
    description = serializers.CharField(max_length=500, required=False, allow_blank=True)
    urgency = serializers.ChoiceField(choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], default='medium')
    
    # Output fields (read_only=True so they aren't expected in the input request body if used both ways)
    predicted_price_min = serializers.IntegerField(read_only=True)
    predicted_price_max = serializers.IntegerField(read_only=True)
    predicted_price_avg = serializers.IntegerField(read_only=True)
    confidence = serializers.DecimalField(max_digits=5, decimal_places=4, read_only=True)
    similar_jobs_count = serializers.IntegerField(read_only=True)

class ProviderMatchingSerializer(serializers.Serializer):
    id_prestataire = serializers.UUIDField()
    nom_entreprise = serializers.CharField()
    note_moyenne = serializers.DecimalField(max_digits=5, decimal_places=2, allow_null=True)
    total_jobs = serializers.IntegerField(allow_null=True)
    prix_moyen = serializers.IntegerField(allow_null=True)
    distance_km = serializers.DecimalField(max_digits=5, decimal_places=2, allow_null=True)
    disponibilite = serializers.CharField(allow_null=True)
    match_score = serializers.DecimalField(max_digits=5, decimal_places=4)
    raisons_match = serializers.ListField(child=serializers.CharField())

class RecommendationFeedbackSerializer(serializers.Serializer):
    id_recommandation = serializers.UUIDField()
    action = serializers.ChoiceField(choices=[('click', 'Click'), ('ignore', 'Ignore'), ('bookmark', 'Bookmark')])
    timestamp = serializers.DateTimeField(required=False)
