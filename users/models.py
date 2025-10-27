from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ARTISAN = 'artisan'
    ASSESSOR = 'assessor'
    CLIENT = 'client'
    ADMIN = 'admin'
    ROLE_CHOICES = [
        (ARTISAN, 'Artisan'),
        (ASSESSOR, 'Assessor'),
        (CLIENT, 'Client'),
        (ADMIN, 'Admin'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ARTISAN)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
