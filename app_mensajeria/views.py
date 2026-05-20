# app_mensajeria/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Mensaje
from django.contrib.auth.models import User

@login_required
def bandeja_entrada(request):
    mensajes = Mensaje.objects.filter(receptor=request.user).order_by('-fecha_envio')
    return render(request, 'app_mensajeria/bandeja_entrada.html', {'mensajes': mensajes})

@login_required
def enviar_mensaje(request):
    usuarios = User.objects.exclude(username=request.user.username)
    if request.method == 'POST':
        nombre_receptor = request.POST.get('receptor_nombre')
        contenido = request.POST.get('contenido')
        try:
            receptor = User.objects.get(username=nombre_receptor)
            Mensaje.objects.create(emisor=request.user, receptor=receptor, contenido=contenido)
            return redirect('bandeja_entrada')
        except User.DoesNotExist:
            return render(request, 'app_mensajeria/enviar_mensaje.html', {'usuarios': usuarios, 'error': 'Usuario no encontrado'})
    return render(request, 'app_mensajeria/enviar_mensaje.html', {'usuarios': usuarios})