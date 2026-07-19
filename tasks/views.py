#creating a view for the task model

from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer

# 1. Handles GET (List all tasks) and POST (Create a new task)
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

# 2. Handles GET (Single task), PUT/PATCH (Update), and DELETE (Destroy)
class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
