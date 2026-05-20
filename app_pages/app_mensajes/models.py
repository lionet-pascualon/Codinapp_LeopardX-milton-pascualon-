from django.db import models
from django.contrib.auth.models import User

class Mensaje(models.Model):
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="enviados")
    receptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="recibidos")
    contenido = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"De {self.emisor} para {self.receptor} ({self.fecha.strftime('%d/%m/%Y')})"