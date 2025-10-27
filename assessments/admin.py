from django.contrib import admin
from .models import Assessment, Question, Submission, Answer

admin.site.register(Assessment)
admin.site.register(Question)
admin.site.register(Submission)
admin.site.register(Answer)
