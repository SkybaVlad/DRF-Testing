from django.db import models

class Lesson(models.Model):
    course = models.ForeignKey('Course.Course', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField()
    order = models.SmallIntegerField()
    duration_minutes = models.PositiveIntegerField()
    is_published = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['course', 'order'],
                name="%(app_label)s_%(class)s_is_unique"
            )
        ]
