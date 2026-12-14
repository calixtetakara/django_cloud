"""
Permissions personnalisées de l'API.
Garantit l'isolation des données entre les différents utilisateurs.
"""

from rest_framework.permissions import BasePermission


class IsTaskOwner(BasePermission):
    """Autorise uniquement le propriétaire d'une tâche à y accéder."""

    def has_object_permission(self, request, view, obj) -> bool:
        return obj.owner == request.user
