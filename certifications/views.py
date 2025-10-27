from rest_framework import generics, permissions
from .models import Certification
from .serializers import CertificationSerializer
from users.permissions import IsClient, IsArtisan


class CertificationListView(generics.ListAPIView):
    """
    GET:
        - Artisans: View their own certificates
        - Clients: View certificates of artisans who passed their assessments
    """
    serializer_class = CertificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'role') and user.role == 'client':
            return Certification.objects.filter(assessment__created_by=user)
        else:
            return Certification.objects.filter(user=user)
