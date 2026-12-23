from rest_framework import serializers
from .models import Conversation, Message


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = (
            'id',
            'conversation',
            'sender',
            'sender_name',
            'content',
            'is_from_finder',
            'is_read',
            'created_at',
        )
        read_only_fields = ('id', 'sender', 'sender_name', 'is_from_finder', 'is_read', 'created_at')

    def get_sender_name(self, obj):
        if obj.sender:
            return f"{obj.sender.first_name} {obj.sender.last_name}"
        return "Personne ayant retrouvé l'objet"


class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    report_category = serializers.CharField(source='recovery_report.object_category', read_only=True)

    class Meta:
        model = Conversation
        fields = ('id', 'recovery_report', 'report_category', 'messages', 'created_at')
        read_only_fields = ('id', 'recovery_report', 'messages', 'report_category', 'created_at')