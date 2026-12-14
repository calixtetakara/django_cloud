"""
Sérialiseurs Django REST Framework pour la transformation JSON
et la validation des règles métier liées aux tâches.
"""

from rest_framework import serializers
from .models import Task

MAX_TASKS_PER_USER = 10
MIN_TITLE_LENGTH = 3


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "is_completed", "priority", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_title(self, value: str) -> str:
        cleaned_title = value.strip()
        if len(cleaned_title) < MIN_TITLE_LENGTH:
            raise serializers.ValidationError(
                f"Le titre doit contenir au moins {MIN_TITLE_LENGTH} caractères."
            )
        return cleaned_title

    def _has_reached_task_limit(self, user) -> bool:
        current_task_count = Task.objects.filter(owner=user).count()
        return current_task_count >= MAX_TASKS_PER_USER

    def validate(self, attrs):
        request = self.context.get("request")
        is_creation = self.instance is None

        if is_creation and request and request.user.is_authenticated:
            if self._has_reached_task_limit(request.user):
                raise serializers.ValidationError(
                    f"Quota maximal de {MAX_TASKS_PER_USER} tâches atteint."
                )
        return attrs
