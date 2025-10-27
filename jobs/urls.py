from django.urls import path
from .views import JobListCreateView, JobDetailView, JobApplicationListCreateView, JobApplicationDetailView
from .views import ReviewListCreateView

urlpatterns = [
    path('', JobListCreateView.as_view(), name='job-list'),
    path('<int:pk>/', JobDetailView.as_view(), name='job-detail'),
    path('applications/', JobApplicationListCreateView.as_view(), name='jobapplication-list'),
    path('applications/<int:pk>/', JobApplicationDetailView.as_view(), name='jobapplication-detail'),
    path('reviews/', ReviewListCreateView.as_view(), name='review-list'),
]
