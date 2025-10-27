from django.urls import path
from .views import (
    AssessmentListCreateView,
    QuestionCreateView,
    SubmitAssessmentView,
    SubmissionListView,
)

urlpatterns = [
    # ---------------------------------------------------
    #  Assessments — list all or create new (Clients)
    # ---------------------------------------------------
    path('', AssessmentListCreateView.as_view(), name='assessment-list-create'),

    # ---------------------------------------------------
    #  Questions — add questions to a specific assessment
    #  Example: POST /api/assessments/3/questions/
    # ---------------------------------------------------
    path('<int:assessment_id>/questions/', QuestionCreateView.as_view(), name='add-question'),

    # ---------------------------------------------------
    #  Submissions — Artisans take assessments
    #  Example: POST /api/assessments/3/submit/
    # ---------------------------------------------------
    path('<int:assessment_id>/submit/', SubmitAssessmentView.as_view(), name='submit-assessment'),

    # ---------------------------------------------------
    #  Results — view submissions (both clients & artisans)
    #  Example: GET /api/assessments/submissions/
    # ---------------------------------------------------
    path('submissions/', SubmissionListView.as_view(), name='submission-list'),
]
