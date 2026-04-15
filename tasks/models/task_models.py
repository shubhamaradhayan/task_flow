from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
class Task(models.Model):
    title = models.CharField(max_length=255)
    due_date = models.DateTimeField()
    status = models.CharField(max_length=55, choices=[("pending", "pending"),("completed", "completed")], default="pending")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reminder_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta :
        indexes = [
            models.Index(fields=["user", "status"])
        ]

