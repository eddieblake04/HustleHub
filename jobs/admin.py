from django.contrib import admin
from .models import Job, JobApplication

admin.site.register(Job)
admin.site.register(JobApplication)
from .models import Review
admin.site.register(Review)
