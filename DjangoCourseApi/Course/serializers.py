from rest_framework import serializers

from Course.models import Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        read_only_fields = ("id",'created_at','updated_at')
        fields = '__all__'