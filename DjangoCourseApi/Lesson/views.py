from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from . import models
from .serializers import LessonSerializer
from own_filters import IsPublishedCourseForeignKeyFilterBackend,IsPublishedLessonFilterBackend

class LessonListAPIView(ListCreateAPIView):
    queryset = models.Lesson.objects.all()
    serializer_class = LessonSerializer
    filter_backends = [
        IsPublishedCourseForeignKeyFilterBackend,
        IsPublishedLessonFilterBackend,
        DjangoFilterBackend
    ]
    filterset_fields = ['course', 'is_published']

class LessonDetailAPIView(RetrieveUpdateDestroyAPIView):
    # should provide only lessons of published courses
    queryset = models.Lesson.objects.all()
    serializer_class = LessonSerializer
    lookup_url_kwarg = 'lesson_id'
    filter_backends = [
        IsPublishedCourseForeignKeyFilterBackend,
        IsPublishedLessonFilterBackend
    ]
