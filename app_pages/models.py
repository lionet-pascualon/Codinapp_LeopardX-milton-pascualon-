from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

class Post(models.Model):
    # Los dos CharFields que pide la consigna
    titulo = models.CharField(max_length=200)
    # Agregamos null=True y blank=True para que sea opcional
    subtitulo = models.CharField(max_length=250, null=True, blank=True)
    # Texto enriquecido para el cuerpo del post (estilo Reddit)
    cuerpo = RichTextField()
    
    # Imagen del post y fecha
    imagen = models.ImageField(upload_to='post_images/', null=True, blank=True)
    fecha = models.DateField(auto_now_add=True)
    
    # Autor vinculado al usuario logueado
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.titulo} | por {self.autor}"

class Comentario(models.Model):
    # Cambiamos 'on_query' por 'on_delete'
    post = models.ForeignKey(Post, related_name='comentarios', on_delete=models.CASCADE)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.autor} en {self.post}"


from django.contrib.auth.models import User


class Mensaje(models.Model):
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enviados_set') # Cambié esto
    receptor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recibidos_set') # Y esto
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"De {self.emisor} para {self.receptor} - {self.fecha_creacion}"        