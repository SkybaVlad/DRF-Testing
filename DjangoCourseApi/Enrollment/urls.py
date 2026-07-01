from django.urls import path

from .views import EnrollmentListApiView, EnrollmentDetailApiViewTest
urlpatterns = [
    path("", EnrollmentListApiView.as_view()),
    path("<int:enrollment_id>/", EnrollmentDetailApiViewTest.as_view()),
]