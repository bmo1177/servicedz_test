from rest_framework import serializers
from prestataires.models import ServiceOffre, Prestataire, CategorieService
from accounts.models import Commune, Wilaya

class SearchServiceSerializer(serializers.ModelSerializer):
    nom_entreprise = serializers.CharField(source='prestataire.nom_entreprise', read_only=True)
    prestataire_verifie = serializers.BooleanField(source='prestataire.est_verifie', read_only=True)
    categorie_nom = serializers.CharField(source='categorie.nom_fr', read_only=True)
    note_moyenne = serializers.FloatField(read_only=True)
    nombre_avis = serializers.IntegerField(read_only=True)
    rank = serializers.FloatField(read_only=True)

    class Meta:
        model = ServiceOffre
        fields = [
            'id_offre', 'titre', 'description', 'prix_dzd', 'duree_estimee_minutes', 'est_disponible',
            'nom_entreprise', 'prestataire_verifie', 'categorie_nom',
            'note_moyenne', 'nombre_avis', 'rank'
        ]

class SearchProviderSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='utilisateur.email', read_only=True)
    nom = serializers.CharField(source='utilisateur.nom', read_only=True)
    prenom = serializers.CharField(source='utilisateur.prenom', read_only=True)
    note_moyenne = serializers.FloatField(read_only=True)
    nombre_avis = serializers.IntegerField(read_only=True)
    similarity = serializers.FloatField(read_only=True)

    class Meta:
        model = Prestataire
        fields = [
            'id_prestataire', 'email', 'nom', 'prenom',
            'nom_entreprise', 'description', 'experience_annees',
            'est_verifie', 'taux_reponse_minutes',
            'certifications', 'communes_couvertes',
            'note_moyenne', 'nombre_avis', 'similarity'
        ]

class AutocompleteSerializer(serializers.Serializer):
    type = serializers.CharField()
    id = serializers.UUIDField()
    libelle = serializers.CharField()

class SearchCategorySerializer(serializers.ModelSerializer):
    service_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = CategorieService
        fields = ['id_categorie', 'nom_fr', 'nom_ar', 'nom_en', 'icone', 'service_count']

class SearchCommuneSerializer(serializers.ModelSerializer):
    wilaya_nom = serializers.CharField(source='wilaya.nom_fr', read_only=True)
    provider_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Commune
        fields = ['id', 'code', 'nom_fr', 'nom_ar', 'wilaya_nom', 'provider_count']
