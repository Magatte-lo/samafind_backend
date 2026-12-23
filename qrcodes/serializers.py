from rest_framework import serializers
from .models import QRCode


class QRCodeSerializer(serializers.ModelSerializer):
    public_url = serializers.ReadOnlyField()

    class Meta:
        model = QRCode
        fields = (
            'id',
            'unique_token',
            'status',
            'created_at',
            'updated_at',
            'public_url',
        )
        read_only_fields = fields