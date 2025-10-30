from django.http import HttpResponse
from django.contrib.auth.models import User

def test_db_connection(request):
    user_count = User.objects.count()
    return HttpResponse(f"Conexión exitosa. Total de usuarios: {user_count}")
