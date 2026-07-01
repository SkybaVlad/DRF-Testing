from django.urls import path
from . import views
from .views import CourseDetailApiViewTest

urlpatterns = [
    path("", views.CourseListApiViewTest.as_view()),
    # path("<int:course_id>", views.CourseDetailAPIView.as_view()),
    path("<int:course_id>", CourseDetailApiViewTest.as_view())
]