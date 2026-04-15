from rest_framework import serializers
from tasks.models.task_models import Task
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id","title", "status", "created_at"]
        read_only_fields = ["id", "created_at"]

        