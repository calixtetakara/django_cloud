import os
from django.db import connections
from django.db.utils import OperationalError
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(["GET"])
def health_check(request):
    # Vérifie si la base de données répond correctement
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
