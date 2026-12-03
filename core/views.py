from django.db import connection
from django.http import JsonResponse


def healthz(request):
    """Used by the deploy script and uptime monitor: app is up and the database answers."""
    with connection.cursor() as cursor:
        cursor.execute('SELECT 1')
    return JsonResponse({'status': 'ok'})
