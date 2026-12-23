from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from reports.models import RecoveryReport
from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer


class MyConversationsListView(APIView):
    """GET /api/messaging/conversations/ — conversations du propriétaire connecté."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        convs = Conversation.objects.filter(
            recovery_report__owner=request.user
        ).select_related('recovery_report').prefetch_related('messages')
        return Response(ConversationSerializer(convs, many=True).data)


class ConversationDetailView(APIView):
    """GET /api/messaging/conversations/<id>/ — détail + messages."""
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        conv = get_object_or_404(
            Conversation.objects.select_related('recovery_report'),
            pk=pk, recovery_report__owner=request.user,
        )
        return Response(ConversationSerializer(conv).data)


class PostMessageView(APIView):
    """POST /api/messaging/conversations/<id>/messages/ — le propriétaire répond."""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        conv = get_object_or_404(
            Conversation, pk=pk, recovery_report__owner=request.user
        )
        content = (request.data.get('content') or '').strip()
        if not content:
            return Response({"detail": "Message vide."}, status=status.HTTP_400_BAD_REQUEST)
        msg = Message.objects.create(
            conversation=conv,
            sender=request.user,
            content=content,
            is_from_finder=False,
        )
        return Response(MessageSerializer(msg).data, status=status.HTTP_201_CREATED)