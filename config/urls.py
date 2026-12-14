"""
Configuration principale des URLs de l'application Django.
Relie les routes HTTP aux vues correspondantes.
"""

from django.contrib import admin
from django.urls import path
from core.views import TaskDetailView, TaskListCreateView, health_check

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health_check"),
    path("api/tasks/", TaskListCreateView.as_view(), name="task_list_create"),
    path("api/tasks/<int:pk>/", TaskDetailView.as_view(), name="task_detail"),
]
