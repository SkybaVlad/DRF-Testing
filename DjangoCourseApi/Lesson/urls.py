from django.urls import path
from . import views

urlpatterns = [
    path("", views.LessonListAPIView.as_view()),
    path("<int:lesson_id>", views.LessonDetailAPIView.as_view()),
]