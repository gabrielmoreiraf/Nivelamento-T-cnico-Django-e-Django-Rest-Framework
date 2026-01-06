from django.shortcuts import render

from rest_framework import viewsets

import tasks.models as task_models
import tasks.serializers as task_serializers
class TaskViewSet(viewsets.ModelViewSet):
  
    queryset = task_models.Task.objects.all()
    serializer_class = task_serializers.TaskSerializer