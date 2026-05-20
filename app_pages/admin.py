from django.contrib import admin
from .models import Post

# Esto hace que aparezca la sección para crear tus posteos tipo Reddit
admin.site.register(Post)