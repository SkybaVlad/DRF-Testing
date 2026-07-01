from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer

from .models import Progress
from Enrollment.models import Enrollment



class ProgressSerializer(ModelSerializer):
    class Meta:
        model = Progress
        fields = '__all__'
        read_only_fields = ('completed_at','id')

    def validate(self, data):

        # if it's put or patch
        if self.instance is not None:
            # if user provide is_completed field
            if data.get('is_completed', None) is not None:
                if not data.get('is_completed') and self.instance.is_completed:
                    raise ValidationError("You can't set is_completed=False")

        lesson = data.get('lesson', None)
        if lesson is None:
            lesson = self.instance.lesson

        if not lesson.is_published:
            raise ValidationError("You can't set is_completed=False")

        course = data.get('course', None)
        if course is None:
            course = lesson.course

        if not course.is_published:
            raise ValidationError("You can't set is_completed=False")

        user = data.get('user', None)
        if user is None:
            user = self.instance.user

        enrollment = Enrollment.objects.filter(user=user,course=course).first()

        if enrollment is None:
            raise ValidationError("To check progress you should enroll on course")

        return data
