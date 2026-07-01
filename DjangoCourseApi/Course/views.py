from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from . import models
from . import serializers
from own_filters import IsPublishedCourseFilterBackend

class CourseListApiViewTest(ListCreateAPIView):
    serializer_class = serializers.CourseSerializer
    queryset = models.Course.objects.all()
    filter_backends = [IsPublishedCourseFilterBackend,DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['difficulty', 'is_published']
    search_fields = ['title']

class CourseDetailApiViewTest(RetrieveUpdateDestroyAPIView):
    serializer_class = serializers.CourseSerializer
    queryset = models.Course.objects.all()
    lookup_url_kwarg = 'course_id'
    filter_backends = [IsPublishedCourseFilterBackend]
