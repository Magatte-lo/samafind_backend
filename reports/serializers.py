from rest_framework import serializers
from .models import RecoveryReport


class RecoveryReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecoveryReport
        fields = (
            'id',
            'owner',
            'qr_code',
            'finder_name',
            'finder_contact',
            'object_category',
            'description',
            'message',
            'status',
            'created_at',
            'updated_at',
        )
        read_only_fields = ('id', 'owner', 'qr_code', 'status', 'created_at', 'updated_at')


class RecoveryReportPublicSerializer(serializers.ModelSerializer):
    """Version réduite pour la page publique (pas d'owner exposé)."""
    class Meta:
        model = RecoveryReport
        fields = (
            'id',
            'object_category',
            'description',
            'message',
            'status',
            'created_at',
        )