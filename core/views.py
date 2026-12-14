"""
Contrôleurs (Vues API) exposant les endpoints de monitoring
et les opérations CRUD sur les tâches personnelles.
"""

import os
from django.db import connections
from django.db.utils import OperationalError
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Task
from .permissions import IsTaskOwner
from .serializers import TaskSerializer


@api_view(["GET"])
def health_check(request):
    try:
        connections["default"].cursor()
        db_status = "connected"
        http_status = status.HTTP_200_OK
        overall_status = "healthy"
    except OperationalError:
        db_status = "disconnected"
        http_status = status.HTTP_503_SERVICE_UNAVAILABLE
        overall_status = "unhealthy"

    return Response(
        {
            "status": overall_status,
            "environment": os.environ.get("APP_ENV", "local"),
            "database": db_status,
        },
        status=http_status,
    )


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsTaskOwner]

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)
