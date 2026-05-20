from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

# Modelos y Formularios locales
from .models import Post, Comentario
from .forms import ComentarioForm

# Importación del modelo Mensaje desde la app de mensajería real
from app_mensajeria.models import Mensaje 


# ==========================================
# # -- VISTAS DE POSTS --
# ==========================================

# # -- LISTAR POSTS (INICIO) --
class PostList(ListView):
    model = Post
    template_name = "app_pages/post_list.html" 
    context_object_name = "posts"
    ordering = ['-id']


# # -- DETALLE DE POST Y COMENTARIOS --
class PostDetail(DetailView):
    model = Post
    template_name = "app_pages/post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = ComentarioForm()
        return context

    def post(self, request, *args, **kwargs):
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = self.get_object()
            comentario.autor = request.user
            comentario.save()
            return redirect('post_detail', pk=self.get_object().pk)


# # -- CREAR UN POST NUEVO --
class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen']
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


# # -- EDITAR/ACTUALIZAR POST --
class PostUpdate(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = "app_pages/post_form.html"
    fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen']
    success_url = reverse_lazy('post_list')


# # -- ELIMINAR POST --
class PostDelete(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = "app_pages/post_confirm_delete.html"
    success_url = reverse_lazy('post_list')


# ==========================================
# # -- VISTAS DE COMENTARIOS --
# ==========================================

# # -- ELIMINAR COMENTARIO --
class ComentarioDelete(LoginRequiredMixin, DeleteView):
    model = Comentario
    template_name = "app_pages/comentario_confirm_delete.html"
    
    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.post.pk})


# ==========================================
# # -- VISTAS DE USUARIOS Y PERFILES --
# ==========================================

# # -- REGISTRO DE NUEVOS USUARIOS (SIGNUP) --
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


# # -- PÁGINA ACERCA DE MÍ (ABOUT) --
def about(request):
    return render(request, 'app_pages/about.html')


# ==========================================
# # -- SISTEMA DE CHAT INTERNO --
# ==========================================

# # -- BANDEJA DE ENTRADA (WHATSAPP STYLE) --
@login_required
def lista_usuarios_chat(request):
    todos_mis_mensajes = Mensaje.objects.filter(
        Q(emisor=request.user) | Q(receptor=request.user)
    ).select_related('emisor', 'receptor')

    usuarios_ids = set()
    for m in todos_mis_mensajes:
        if m.emisor == request.user:
            usuarios_ids.add(m.receptor.id)
        else:
            usuarios_ids.add(m.emisor.id)

    usuarios_con_chat = User.objects.filter(id__in=usuarios_ids)
    otros_usuarios = User.objects.exclude(id__in=usuarios_ids).exclude(id=request.user.id)
    hay_conversaciones = usuarios_con_chat.exists()

    return render(request, 'app_mensajeria/bandeja_entrada.html',{
        'usuarios_con_chat': usuarios_con_chat,
        'otros_usuarios': otros_usuarios,
        'hay_mensajes': hay_conversaciones
    })


# # -- SALA DE CHAT INDIVIDUAL --
@login_required
def chat_con_usuario(request, username):
    otro_usuario = get_object_or_404(User, username=username)
    
    if request.method == 'POST':
        contenido = request.POST.get('contenido')
        if contenido:
            Mensaje.objects.create(
                emisor=request.user,
                receptor=otro_usuario,
                contenido=contenido
            )
            return redirect('chat_con_usuario', username=username)

    # CORRECCIÓN AQUÍ: Usamos 'fecha_envio' que es el campo real de tu base de datos
    mensajes = Mensaje.objects.filter(
        (Q(emisor=request.user) & Q(receptor=otro_usuario)) | 
        (Q(emisor=otro_usuario) & Q(receptor=request.user))
    ).order_by('fecha_envio')

    return render(request, 'app_pages/chat_detalle.html', {
        'mensajes': mensajes,
        'otro_usuario': otro_usuario
    })