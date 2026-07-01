
from rest_framework.filters import BaseFilterBackend

class IsPublishedCourseForeignKeyFilterBackend(BaseFilterBackend):
    # used for models that have course field as foreign key
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(course__is_published=True)

class IsPublishedCourseFilterBackend(BaseFilterBackend):
    # used for filtering Course instances directly
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(is_published=True)

class IsPublishedLessonFilterBackend(BaseFilterBackend):
    # used for filtering Lesson instances directly
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(is_published=True)

class IsPublishedLessonForeignKeyFilterBackend(BaseFilterBackend):
    # used for models that have course field as foreign key
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(lesson__is_published=True)

class IsPublishedLessonCourseForeignKeyFilterBackend(BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(lesson__course__is_published=True)
