from django.urls import path
from .views import (
    AdminOverviewView,
    AdminUserGrowthView,
    AdminJobsDistributionView,
    AdminRevenueByMonthView,
    AdminVerificationsPendingView,
    PrestataireOverviewView,
    PrestataireEarningsByMonthView,
    PrestataireReviewDistributionView,
    DemandeurOverviewView,
    DemandeurSpendingByMonthView,
    DashboardExportView
)

urlpatterns = [
    # Admin
    path('admin/overview/', AdminOverviewView.as_view(), name='dashboard-admin-overview'),
    path('admin/users/', AdminUserGrowthView.as_view(), name='dashboard-admin-users'),
    path('admin/jobs/', AdminJobsDistributionView.as_view(), name='dashboard-admin-jobs'),
    path('admin/revenue/', AdminRevenueByMonthView.as_view(), name='dashboard-admin-revenue'),
    path('admin/verifications/', AdminVerificationsPendingView.as_view(), name='dashboard-admin-verifications'),

    # Prestataire
    path('prestataire/overview/', PrestataireOverviewView.as_view(), name='dashboard-prestataire-overview'),
    path('prestataire/earnings/', PrestataireEarningsByMonthView.as_view(), name='dashboard-prestataire-earnings'),
    path('prestataire/reviews/', PrestataireReviewDistributionView.as_view(), name='dashboard-prestataire-reviews'),

    # Demandeur
    path('demandeur/overview/', DemandeurOverviewView.as_view(), name='dashboard-demandeur-overview'),
    path('demandeur/spending/', DemandeurSpendingByMonthView.as_view(), name='dashboard-demandeur-spending'),

    # Export
    path('export/', DashboardExportView.as_view(), name='dashboard-export'),
]
