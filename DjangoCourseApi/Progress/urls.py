from django.urls import path

from .views import ProgressListApiView, ProgressDetailApiView

urlpatterns = [
    path("", ProgressListApiView.as_view()),
    path("<int:progress_id>", ProgressDetailApiView.as_view()),
]