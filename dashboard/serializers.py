from rest_framework import serializers

class AdminOverviewSerializer(serializers.Serializer):
    total_users = serializers.IntegerField()
    total_prestataires = serializers.IntegerField()
    total_demandeurs = serializers.IntegerField()
    total_commandes = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    pending_verifications = serializers.IntegerField()
    active_sessions_24h = serializers.IntegerField()

class UserGrowthSerializer(serializers.Serializer):
    date = serializers.DateField()
    new_users = serializers.IntegerField()
    role = serializers.CharField()

class RevenueByMonthSerializer(serializers.Serializer):
    month = serializers.DateField()
    total_revenue = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_jobs = serializers.IntegerField()

class PrestataireOverviewSerializer(serializers.Serializer):
    total_jobs = serializers.IntegerField()
    completed_jobs = serializers.IntegerField()
    total_earnings = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_rating = serializers.DecimalField(max_digits=3, decimal_places=2)
    total_reviews = serializers.IntegerField()

class ReviewDistributionSerializer(serializers.Serializer):
    note = serializers.IntegerField()
    count = serializers.IntegerField()
    percentage = serializers.DecimalField(max_digits=5, decimal_places=2)

class DemandeurOverviewSerializer(serializers.Serializer):
    total_commandes = serializers.IntegerField()
    total_spending = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_rating_given = serializers.DecimalField(max_digits=3, decimal_places=2)
