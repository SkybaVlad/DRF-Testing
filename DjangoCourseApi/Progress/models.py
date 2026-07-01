from django.contrib.auth.models import User
from django.db import models

from Lesson.models import Lesson
from django.utils import timezone


class Progress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    is_completed = models.BooleanField()
    completed_at = models.DateTimeField(editable=False, null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'lesson'],
                                    name="%(app_label)s_%(class)s_is_unique")
        ]

    def save(self, **kwargs):
        if self.is_completed:
            self.completed_at = timezone.now()
        super().save(**kwargs)


