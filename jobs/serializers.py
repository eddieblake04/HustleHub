from rest_framework import serializers
from .models import Job

class JobSerializer(serializers.ModelSerializer):
    client = serializers.ReadOnlyField(source='client.username')

    class Meta:
        model = Job
        fields = ['id', 'client', 'title', 'description', 'location', 'budget', 'status', 'created_at']

from .models import JobApplication

class JobApplicationSerializer(serializers.ModelSerializer):
    artisan = serializers.ReadOnlyField(source='artisan.username')
    job_title = serializers.ReadOnlyField(source='job.title')

    class Meta:
        model = JobApplication
        fields = ['id', 'job', 'job_title', 'artisan', 'cover_note', 'status', 'applied_at']

from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    client = serializers.ReadOnlyField(source='client.username')
    artisan = serializers.ReadOnlyField(source='artisan.username')
    job_title = serializers.ReadOnlyField(source='job.title')

    class Meta:
        model = Review
        fields = ['id', 'job', 'job_title', 'client', 'artisan', 'rating', 'comment', 'created_at']

