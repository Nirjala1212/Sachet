from django.db import models
from django.conf import settings


class TrustedContact(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='trusted_contacts'
    )

    name = models.CharField(max_length=100)

    phone_number = models.CharField(max_length=20)

    email = models.EmailField(blank=True)

    relationship = models.CharField(max_length=50)

    is_primary = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name