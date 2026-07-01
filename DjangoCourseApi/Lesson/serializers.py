from rest_framework import serializers
from Lesson.models import Lesson
from rest_framework.exceptions import ValidationError


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'
        read_only_fields = ('id','created_at', 'updated_at')

    def validate(self, data):
        # get from user
        is_published = data.get('is_published', None)
        course = data.get('course', None)

        # if not provided -> it's not put method so we can use instance
        if is_published is None:
            is_published = self.instance.is_published

        if course is None:
            course = self.instance.course

        # check final state
        if is_published and not course.is_published:
            raise ValidationError('The course must be published')

        return data