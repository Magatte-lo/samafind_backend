import uuid
from django.conf import settings
from django.db import models


class QRCode(models.Model):
    STATUS_ACTIVE = 'active'
    STATUS_REVOKED = 'revoked'
    STATUS_CHOICES = [
        (STATUS_ACTIVE, 'Actif'),
        (STATUS_REVOKED, 'Révoqué'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='qr_code',
    )
    unique_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'QR Code'
        verbose_name_plural = 'QR Codes'

    def __str__(self):
        return f"QRCode de {self.user.email} ({self.status})"

    def revoke(self):
        """Révoque le QR code courant."""
        self.status = self.STATUS_REVOKED
        self.save(update_fields=['status', 'updated_at'])

    def regenerate(self):
        """Révoque l'ancien token et en génère un nouveau."""
        self.unique_token = uuid.uuid4()
        self.status = self.STATUS_ACTIVE
        self.save(update_fields=['unique_token', 'status', 'updated_at'])

    @property
    def public_url(self):
        from django.conf import settings as dj_settings
        base = dj_settings.PUBLIC_BASE_URL.rstrip('/')
        return f"{base}/p/{self.unique_token}/"