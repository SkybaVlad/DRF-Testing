from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.generics import RetrieveDestroyAPIView, ListCreateAPIView
from .models import Enrollment
from .serializers import EnrollmentSerializer
from own_filters import IsPublishedCourseForeignKeyFilterBackend

class EnrollmentListApiView(ListCreateAPIView):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    filterset_fields = ['user','course']
    filter_backends = [IsPublishedCourseForeignKeyFilterBackend,DjangoFilterBackend]

# RetrieveDestroyAPIView derived fron GenericApiView class and some mixins
class EnrollmentDetailApiViewTest(RetrieveDestroyAPIView):
    serializer_class = EnrollmentSerializer
    queryset = Enrollment.objects.all()
    lookup_url_kwarg = 'enrollment_id'
    lookup_field = 'id'
    filter_backends = [IsPublishedCourseForeignKeyFilterBackend]
