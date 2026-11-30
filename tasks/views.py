from django.shortcuts import render
from django.tasks import Task
from rest_framework import viewsets

from tasks.models import Task
from django_filters.rest_framework import DjangoFilterBackend

from tasks.serializers import TaskSerializer

# Create your views here.
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
   