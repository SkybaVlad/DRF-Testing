from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from .models import Progress
from .serializers import ProgressSerializer
from Enrollment.models import Enrollment
from own_filters import IsPublishedLessonCourseForeignKeyFilterBackend, IsPublishedLessonForeignKeyFilterBackend

class ProgressListApiView(ListCreateAPIView):
    serializer_class = ProgressSerializer
    queryset = Progress.objects.all()
    filter_backends = [IsPublishedLessonCourseForeignKeyFilterBackend,
                       IsPublishedLessonForeignKeyFilterBackend,
                       DjangoFilterBackend]
    # "course" will be error
    filterset_fields = ["user", "lesson__course", "lesson", "is_completed"]

class ProgressDetailApiView(RetrieveUpdateDestroyAPIView):
    lookup_url_kwarg = 'progress_id'
    queryset = Progress.objects.all()
    serializer_class = ProgressSerializer
    filter_backends = [IsPublishedLessonCourseForeignKeyFilterBackend, IsPublishedLessonForeignKeyFilterBackend]
