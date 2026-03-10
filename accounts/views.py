"""
accounts/views.py
Smart Local Platform — Groupe 1
Vues API: Register, Login (JWT), Me, Password Reset
"""

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Utilisateur
from .serializers import (
    RegisterSerializer,
    UtilisateurSerializer,
    CustomTokenObtainPairSerializer,
    PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer,
)


# ──────────────────────────────────────────────
# POST /api/auth/register/
# ──────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    """Inscription d'un nouvel utilisateur (customer ou contractor)."""
    queryset = Utilisateur.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        utilisateur = serializer.save()
        return Response(
            UtilisateurSerializer(utilisateur).data,
            status=status.HTTP_201_CREATED,
        )


# ──────────────────────────────────────────────
# POST /api/auth/login/
# ──────────────────────────────────────────────

class CustomTokenObtainPairView(TokenObtainPairView):
    """Login JWT avec role, nom et prenom dans le payload du token."""
    serializer_class = CustomTokenObtainPairSerializer


# ──────────────────────────────────────────────
# GET /api/auth/me/
# ──────────────────────────────────────────────

class MeView(generics.RetrieveAPIView):
    """Retourne les informations de l'utilisateur connecté et son profil."""
    serializer_class = UtilisateurSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


# ──────────────────────────────────────────────
# POST /api/auth/password-reset/
# ──────────────────────────────────────────────

class PasswordResetRequestView(generics.GenericAPIView):
    """Demande de réinitialisation du mot de passe (envoie un token)."""
    serializer_class = PasswordResetRequestSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        # Toujours retourner 200 même si l'email n'existe pas (sécurité)
        return Response(
            {"message": "Si cet email existe, un lien de réinitialisation a été envoyé."},
            status=status.HTTP_200_OK,
        )


# ──────────────────────────────────────────────
# POST /api/auth/password-reset/confirm/
# ──────────────────────────────────────────────

class PasswordResetConfirmView(generics.GenericAPIView):
    """Confirme la réinitialisation avec le token et le nouveau mot de passe."""
    serializer_class = PasswordResetConfirmSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"message": "Mot de passe réinitialisé avec succès."},
            status=status.HTTP_200_OK,
        )
