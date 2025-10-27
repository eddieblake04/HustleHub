from django.db import models
from django.utils import timezone
from users.models import User
from assessments.models import Assessment


class Certification(models.Model):
    STATUS_CHOICES = [
        ('issued', 'Issued'),
        ('revoked', 'Revoked'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='certifications')
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='certifications')
    issued_at = models.DateTimeField(default=timezone.now)
    qr_code_path = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='issued')

    class Meta:
        unique_together = ('user', 'assessment')

    def __str__(self):
        return f"Certificate for {self.user.username} - {self.assessment.title}"
