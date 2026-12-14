"""
Définition du modèle métier Task représentant une tâche personnelle.
Encapsule la structure de la table en base de données et ses contraintes.
"""

from django.conf import settings
from django.db import models


class Task(models.Model):
    PRIORITY_LOW = 1
    PRIORITY_NORMAL = 2
    PRIORITY_URGENT = 3

    PRIORITY_CHOICES = [
        (PRIORITY_LOW, "Basse"),
        (PRIORITY_NORMAL, "Normale"),
        (PRIORITY_URGENT, "Urgente"),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
    )
    title = models.CharField(max_length=150)
    is_completed = models.BooleanField(default=False)
    priority = models.IntegerField(
        choices=PRIORITY_CHOICES,
        default=PRIORITY_NORMAL,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title
