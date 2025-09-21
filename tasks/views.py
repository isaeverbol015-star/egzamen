from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by('-create')
    serializer_class = TaskSerializer
    permission_classes =  [IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.query_params.get('is_completed')
        if status is not None:
            queryset = queryset.filter(is_completed=status.lower() == 'true')
        return queryset