from rest_framework import serializers

import tasks.models as task_models
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = task_models.Task
        fields = ['id', 'título', 'feita', 'data']
        read_only_fields = ['id', 'created_at', 'updated_at']
