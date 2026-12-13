from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('author', 'Author'),
        ('reviewer', 'Reviewer'),
        ('editor', 'Editor / Admin'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='author')
    affiliation = models.CharField(max_length=255, blank=True)
    whatsapp_number = models.CharField(max_length=20, blank=True)
    specialization = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.get_role_display()})"