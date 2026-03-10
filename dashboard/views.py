from django.utils import timezone
from django.db.models import Sum, Count, Avg, Case, When, IntegerField
from django.db.models.functions import TruncMonth, TruncDate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from accounts.models import Utilisateur, HistoriqueConnexion
from prestataires.models import Prestataire, ServiceOffre
from commandes.models import Commande, Avis

from accounts.permissions import IsAdminRole, IsContractor, IsCustomer
from .serializers import (
    AdminOverviewSerializer,
    UserGrowthSerializer,
    RevenueByMonthSerializer,
    PrestataireOverviewSerializer,
    ReviewDistributionSerializer,
    DemandeurOverviewSerializer
)


class AdminOverviewView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        total_users = Utilisateur.objects.filter(est_actif=True).count()
        total_prestataires = Utilisateur.objects.filter(role='contractor', est_actif=True).count()
        total_demandeurs = Utilisateur.objects.filter(role='customer', est_actif=True).count()
        total_commandes = Commande.objects.count()

        rev_result = Commande.objects.filter(statut='terminee').aggregate(total=Sum('budget_dzd'))
        total_revenue = rev_result['total'] or 0.0

        pending_verifications = Prestataire.objects.filter(est_verifie=False).count()

        # Active sessions in last 24h
        time_24h_ago = timezone.now() - timezone.timedelta(hours=24)
        active_sessions_24h = HistoriqueConnexion.objects.filter(
            timestamp__gte=time_24h_ago, succes=True
        ).count()

        data = {
            'total_users': total_users,
            'total_prestataires': total_prestataires,
            'total_demandeurs': total_demandeurs,
            'total_commandes': total_commandes,
            'total_revenue': total_revenue,
            'pending_verifications': pending_verifications,
            'active_sessions_24h': active_sessions_24h,
        }
        serializer = AdminOverviewSerializer(data)
        return Response(serializer.data)


class AdminUserGrowthView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        time_30_days_ago = timezone.now() - timezone.timedelta(days=30)
        
        users_growth = Utilisateur.objects.filter(
            date_inscription__gte=time_30_days_ago
        ).annotate(
            date=TruncDate('date_inscription')
        ).values('date', 'role').annotate(
            new_users=Count('id_utilisateur')
        ).order_by('date')

        # Since it might have gaps, we just return the raw annotated data for the frontend to handle
        serializer = UserGrowthSerializer(users_growth, many=True)
        return Response(serializer.data)


class AdminJobsDistributionView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        jobs_dist = Commande.objects.values('statut').annotate(count=Count('id_commande'))
        return Response(jobs_dist)


class AdminRevenueByMonthView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        time_12_months_ago = timezone.now() - timezone.timedelta(days=365)
        revenue_data = Commande.objects.filter(
            statut='terminee',
            created_at__gte=time_12_months_ago
        ).annotate(
            month=TruncMonth('created_at')
        ).values('month').annotate(
            total_revenue=Sum('budget_dzd'),
            total_jobs=Count('id_commande')
        ).order_by('month')
        
        # Need to cast month from datetime back to date for serializer if needed
        for row in revenue_data:
            if row['month']:
                row['month'] = row['month'].date()
            if row['total_revenue'] is None:
                row['total_revenue'] = 0

        serializer = RevenueByMonthSerializer(revenue_data, many=True)
        return Response(serializer.data)


class AdminVerificationsPendingView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        # We can just return a basic list of not verified providers
        # Usually we'd return a paginated list with a Prestataire serializer
        # but here we'll just return counts by commune or a simple list with basic info
        pending = Prestataire.objects.filter(est_verifie=False).select_related('utilisateur').values(
            'id_prestataire', 
            'utilisateur__email', 
            'utilisateur__nom', 
            'utilisateur__prenom', 
            'created_at'
        )
        return Response(list(pending))


# ── PRESTATAIRE VIEWS ──

class PrestataireOverviewView(APIView):
    permission_classes = [IsContractor]

    def get(self, request):
        try:
            prestataire = request.user.prestataire_profil
        except Prestataire.DoesNotExist:
            return Response({"error": "Profil prestataire introuvable."}, status=status.HTTP_404_NOT_FOUND)

        total_jobs = Commande.objects.filter(prestataire=prestataire).count()
        completed_jobs = Commande.objects.filter(prestataire=prestataire, statut='terminee').count()
        
        rev_result = Commande.objects.filter(prestataire=prestataire, statut='terminee').aggregate(total=Sum('budget_dzd'))
        total_earnings = rev_result['total'] or 0.0

        # Note based on Avis model linking a commande to the id_cible (which is the utilisateur)
        avg_note = Avis.objects.filter(id_cible=request.user).aggregate(avg=Avg('note'))
        average_rating = avg_note['avg'] or 0.0

        total_reviews = Avis.objects.filter(id_cible=request.user).count()

        data = {
            'total_jobs': total_jobs,
            'completed_jobs': completed_jobs,
            'total_earnings': total_earnings,
            'average_rating': average_rating,
            'total_reviews': total_reviews,
        }
        serializer = PrestataireOverviewSerializer(data)
        return Response(serializer.data)


class PrestataireEarningsByMonthView(APIView):
    permission_classes = [IsContractor]

    def get(self, request):
        try:
            prestataire = request.user.prestataire_profil
        except Prestataire.DoesNotExist:
            return Response({"error": "Profil prestataire introuvable."}, status=status.HTTP_404_NOT_FOUND)

        time_12_months_ago = timezone.now() - timezone.timedelta(days=365)
        revenue_data = Commande.objects.filter(
            prestataire=prestataire,
            statut='terminee',
            created_at__gte=time_12_months_ago
        ).annotate(
            month=TruncMonth('created_at')
        ).values('month').annotate(
            total_revenue=Sum('budget_dzd'),
            total_jobs=Count('id_commande')
        ).order_by('month')
        
        for row in revenue_data:
            if row['month']:
                row['month'] = row['month'].date()
            if row['total_revenue'] is None:
                row['total_revenue'] = 0

        serializer = RevenueByMonthSerializer(revenue_data, many=True)
        return Response(serializer.data)


class PrestataireReviewDistributionView(APIView):
    permission_classes = [IsContractor]

    def get(self, request):
        total_reviews = Avis.objects.filter(id_cible=request.user).count()
        
        if total_reviews == 0:
            return Response([])

        dist = Avis.objects.filter(id_cible=request.user).values('note').annotate(
            count=Count('id_avis')
        ).order_by('-note')
        
        results = []
        for item in dist:
            item['percentage'] = round((item['count'] / total_reviews) * 100, 2)
            results.append(item)
            
        serializer = ReviewDistributionSerializer(results, many=True)
        return Response(serializer.data)


# ── DEMANDEUR VIEWS ──

class DemandeurOverviewView(APIView):
    permission_classes = [IsCustomer]

    def get(self, request):
        try:
            demandeur = request.user.demandeur_profil
        except:
            return Response({"error": "Profil demandeur introuvable."}, status=status.HTTP_404_NOT_FOUND)

        total_commandes = Commande.objects.filter(demandeur=demandeur).count()
        rev_result = Commande.objects.filter(demandeur=demandeur, statut='terminee').aggregate(total=Sum('budget_dzd'))
        total_spending = rev_result['total'] or 0.0

        avg_note = Avis.objects.filter(id_auteur=request.user).aggregate(avg=Avg('note'))
        average_rating_given = avg_note['avg'] or 0.0

        data = {
            'total_commandes': total_commandes,
            'total_spending': total_spending,
            'average_rating_given': average_rating_given
        }
        serializer = DemandeurOverviewSerializer(data)
        return Response(serializer.data)


class DemandeurSpendingByMonthView(APIView):
    permission_classes = [IsCustomer]

    def get(self, request):
        try:
            demandeur = request.user.demandeur_profil
        except:
            return Response({"error": "Profil demandeur introuvable."}, status=status.HTTP_404_NOT_FOUND)

        time_12_months_ago = timezone.now() - timezone.timedelta(days=365)
        revenue_data = Commande.objects.filter(
            demandeur=demandeur,
            statut='terminee',
            created_at__gte=time_12_months_ago
        ).annotate(
            month=TruncMonth('created_at')
        ).values('month').annotate(
            total_revenue=Sum('budget_dzd'),
            total_jobs=Count('id_commande')
        ).order_by('month')
        
        for row in revenue_data:
            if row['month']:
                row['month'] = row['month'].date()
            if row['total_revenue'] is None:
                row['total_revenue'] = 0

        serializer = RevenueByMonthSerializer(revenue_data, many=True)
        return Response(serializer.data)


class DashboardExportView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        # We simulate export generation here
        return Response({
            "message": "Export initiated.",
            "download_url": "https://api.smartlocalplatform.dz/exports/dashboard_stats_2026.csv"
        })
