from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import RecoveryReport
from .serializers import RecoveryReportSerializer


class MyReportsListView(generics.ListAPIView):
    """GET /api/reports/ — liste des signalements du propriétaire connecté."""
    permission_classes = [IsAuthenticated]
    serializer_class = RecoveryReportSerializer

    def get_queryset(self):
        return RecoveryReport.objects.filter(owner=self.request.user)


class MyReportDetailView(generics.RetrieveUpdateAPIView):
    """GET/PATCH /api/reports/<id>/ — détail d'un signalement (propriétaire uniquement)."""
    permission_classes = [IsAuthenticated]
    serializer_class = RecoveryReportSerializer

    def get_queryset(self):
        return RecoveryReport.objects.filter(owner=self.request.user)