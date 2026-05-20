from django.urls import path

from .views import (
    PostCreate, PostList, PostDetail, PostUpdate, PostDelete, 
    about, 
    ComentarioDelete, chat_con_usuario,
    lista_usuarios_chat
)

urlpatterns = [
    
    path('about/', about, name='about'), 

    
    path('', PostList.as_view(), name='post_list'),
    path('crear/', PostCreate.as_view(), name='post_create'),
    path('post/<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('post/editar/<int:pk>/', PostUpdate.as_view(), name='post_update'),
    path('post/borrar/<int:pk>/', PostDelete.as_view(), name='post_delete'),
    
    # Ruta para borrar comentarios
    path('comentario/borrar/<int:pk>/', ComentarioDelete.as_view(), name='comentario_delete'),
    path('chat/<str:username>/', chat_con_usuario, name='chat_con_usuario'),
    
    path('mensajes/', lista_usuarios_chat, name='bandeja_entrada'),
]