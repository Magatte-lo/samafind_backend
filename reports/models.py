import uuid
from django.conf import settings
from django.db import models


class RecoveryReport(models.Model):
    STATUS_OPEN = 'open'
    STATUS_RESOLVED = 'resolved'
    STATUS_CLOSED = 'closed'
    STATUS_CHOICES = [
        (STATUS_OPEN, 'Ouvert'),
        (STATUS_RESOLVED, 'Restitué'),
        (STATUS_CLOSED, 'Fermé'),
    ]

    OBJECT_CATEGORIES = [
        ('phone', 'Téléphone'),
        ('wallet', 'Portefeuille'),
        ('keys', 'Clés'),
        ('bag', 'Sac'),
        ('laptop', 'Ordinateur'),
        ('notebook', 'Cahier'),
        ('other', 'Autre'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='recovery_reports',
    )
    qr_code = models.ForeignKey(
        'qrcodes.QRCode',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reports',
    )
    finder_name = models.CharField(max_length=100, blank=True)
    finder_contact = models.CharField(max_length=150, blank=True)
    object_category = models.CharField(max_length=20, choices=OBJECT_CATEGORIES)
    description = models.TextField(blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Signalement'
        verbose_name_plural = 'Signalements'

    def __str__(self):
        return f"Signalement {self.object_category} → {self.owner.email} ({self.status})"