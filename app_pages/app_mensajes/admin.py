from django.contrib import admin
from .models import Mensaje

# Esto permite gestionar los mensajes entre usuarios
admin.site.register(Mensaje)