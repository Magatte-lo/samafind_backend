import uuid

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra):
        if not email:
            raise ValueError("L'email est obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra):
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra)


class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    institution = models.CharField(max_length=150, blank=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name} <{self.email}>"


class PublicProfile(models.Model):
    CONTACT_EMAIL = 'email'
    CONTACT_PHONE = 'phone'
    CONTACT_MESSAGING = 'messaging'
    CONTACT_CHOICES = [
        (CONTACT_EMAIL, 'Email'),
        (CONTACT_PHONE, 'Téléphone'),
        (CONTACT_MESSAGING, 'Messagerie interne'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='public_profile',
    )
    public_name = models.CharField(
        max_length=100,
        blank=True,
        help_text="Nom affiché publiquement (ex: 'Awa D.'). Laisser vide = prénom seul.",
    )
    custom_message = models.TextField(
        blank=True,
        help_text="Message affiché à la personne qui scanne (ex: 'Merci de me contacter').",
    )
    public_institution = models.CharField(max_length=150, blank=True)
    contact_preferences = models.CharField(
        max_length=20,
        choices=CONTACT_CHOICES,
        default=CONTACT_MESSAGING,
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profil public de {self.user.email}"

    def save(self, *args, **kwargs):
        if not self.public_name:
            self.public_name = f"{self.user.first_name} {self.user.last_name[:1]}."
        super().save(*args, **kwargs)