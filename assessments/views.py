from rest_framework import generics, permissions, status
from rest_framework.response import Response

from users.permissions import IsClient, IsArtisan
from .models import Assessment, Question, Submission, Answer
from .serializers import (
    AssessmentSerializer,
    QuestionSerializer,
    SubmissionSerializer,
    AnswerSerializer,
)


# =========================================================
#  ASSESSMENTS — Created and managed by Clients (Assessors)
# =========================================================

class AssessmentListCreateView(generics.ListCreateAPIView):
    """
    GET: List all assessments
    POST: Create a new assessment (client only)
    """
    queryset = Assessment.objects.all().order_by('-created_at')
    serializer_class = AssessmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]

    def perform_create(self, serializer):
        # Automatically link the logged-in client as the creator
        serializer.save(created_by=self.request.user)


# =========================================================
#  QUESTIONS — Add questions to assessments (Client only)
# =========================================================

class QuestionCreateView(generics.CreateAPIView):
    """
    POST: Add a question to a specific assessment
    """
    serializer_class = QuestionSerializer
    permission_classes = [permissions.IsAuthenticated, IsClient]

    def perform_create(self, serializer):
        assessment_id = self.kwargs.get('assessment_id')
        serializer.save(assessment_id=assessment_id)


# =========================================================
#  SUBMISSIONS — Artisans take assessments
# =========================================================

class SubmitAssessmentView(generics.CreateAPIView):
    """
    POST: Submit answers for an assessment (Artisan only)
    Automatically calculates score and issues certificate if passed
    """
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated, IsArtisan]

    def create(self, request, *args, **kwargs):
        assessment_id = kwargs.get('assessment_id')
        assessment = Assessment.objects.get(id=assessment_id)
        user = request.user
        answers_data = request.data.get('answers', [])

        # Create submission
        submission = Submission.objects.create(assessment=assessment, artisan=user)
        score = 0
        total = len(answers_data)

        for ans in answers_data:
            question = Question.objects.get(id=ans['question'])
            selected = ans['selected_option']

            # Save each answer
            Answer.objects.create(
                submission=submission,
                question=question,
                selected_option=selected
            )

            # Evaluate score
            if selected == question.correct_option:
                score += 1

        # Calculate percentage
        submission.score = (score / total) * 100 if total > 0 else 0
        submission.save()

        # Import inside the function to avoid circular import issues
        from certifications.models import Certification

        # Automatically issue certificate if score >= 70%
        if submission.score >= 70:
            Certification.objects.get_or_create(
                user=user,
                assessment=assessment,
                defaults={'status': 'issued'}
            )

        return Response({'score': submission.score}, status=status.HTTP_201_CREATED)


# =========================================================
#  RESULTS — Artisans and Clients can view submissions
# =========================================================

class SubmissionListView(generics.ListAPIView):
    """
    GET:
        - Clients: View all submissions for their assessments
        - Artisans: View their own submissions
    """
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'role') and user.role == 'client':
            # Client sees all submissions for their assessments
            return Submission.objects.filter(assessment__created_by=user).order_by('-submitted_at')
        else:
            # Artisan sees only their own submissions
            return Submission.objects.filter(artisan=user).order_by('-submitted_at')
