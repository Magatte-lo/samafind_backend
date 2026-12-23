from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, PublicProfile
from qrcodes.models import QRCode


@receiver(post_save, sender=User)
def create_user_related_objects(sender, instance, created, **kwargs):
    if created:
        QRCode.objects.create(user=instance)
        PublicProfile.objects.create(user=instance)