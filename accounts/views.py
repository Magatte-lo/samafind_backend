from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import PublicProfile
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    PublicProfileSerializer,
)


class RegisterView(generics.CreateAPIView):
    """POST /api/auth/register/ — inscription + génération auto QR/ProfilPublic."""
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            UserSerializer(user).data,
            status=status.HTTP_201_CREATED,
        )


class MeView(APIView):
    """GET/PATCH /api/auth/me/ — profil de l'utilisateur connecté."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        user = request.user
        user_fields = ['first_name', 'last_name', 'phone', 'institution']
        for f in user_fields:
            if f in request.data:
                setattr(user, f, request.data[f])
        user.save()

        # Mise à jour du profil public si fourni
        if 'public_profile' in request.data:
            profile, _ = PublicProfile.objects.get_or_create(user=user)
            serializer = PublicProfileSerializer(profile, data=request.data['public_profile'], partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()

        return Response(UserSerializer(user).data)


class LoginView(TokenObtainPairView):
    """POST /api/auth/login/ — renvoie access + refresh."""
    permission_classes = [AllowAny]