from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from .models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'
        read_only_fields = ('enrolled_at', "id")

    def validate(self, data):

        # if we try to enroll on unpublished course
        if not data['course'].is_published:
            raise ValidationError('This course is not published')

        return data