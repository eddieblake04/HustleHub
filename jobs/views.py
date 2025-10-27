from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response

from users.permissions import IsClient, IsArtisan
from .models import Job, JobApplication, Review
from .serializers import JobSerializer, JobApplicationSerializer, ReviewSerializer


# =========================================================
#  JOBS — Clients create and manage jobs
# =========================================================

class JobListCreateView(generics.ListCreateAPIView):
    """
    GET: List all jobs (any authenticated user)
    POST: Create a new job (clients only)
    """
    queryset = Job.objects.all().order_by('-created_at')
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]

    def perform_create(self, serializer):
        # Automatically link logged-in user as client
        serializer.save(client=self.request.user)


class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve a job
    PUT/PATCH/DELETE: Update or delete (client only)
    """
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]


# =========================================================
#  JOB APPLICATIONS — Artisans apply for jobs
# =========================================================

class JobApplicationListCreateView(generics.ListCreateAPIView):
    """
    GET: 
        - Clients: View all applications for their jobs
        - Artisans: View their own applications
    POST: 
        - Artisans: Apply for a job
    """
    serializer_class = JobApplicationSerializer
    permission_classes = [permissions.IsAuthenticated, IsArtisan]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'role') and user.role == 'client':
            # Clients see applications for their own jobs
            return JobApplication.objects.filter(job__client=user).order_by('-applied_at')
        else:
            # Artisans see their own job applications
            return JobApplication.objects.filter(artisan=user).order_by('-applied_at')

    def perform_create(self, serializer):
        serializer.save(artisan=self.request.user)


class JobApplicationDetailView(generics.RetrieveUpdateAPIView):
    """
    GET: View a single application
    PATCH: Clients can update application status (accept/reject)
    """
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]


# =========================================================
#  REVIEWS — Clients review artisans after job completion
# =========================================================

class ReviewListCreateView(generics.ListCreateAPIView):
    """
    GET: 
        - Clients: See reviews they've written
        - Artisans: See reviews they've received
    POST:
        - Clients: Leave a review for an artisan
    """
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'role') and user.role == 'client':
            return Review.objects.filter(client=user).order_by('-created_at')
        else:
            return Review.objects.filter(artisan=user).order_by('-created_at')

    def perform_create(self, serializer):
        job_id = self.request.data.get('job')
        job = Job.objects.get(id=job_id)
        # Review is tied to client, artisan, and the job itself
        serializer.save(client=self.request.user, artisan=job.client, job=job)
