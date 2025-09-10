from django.urls import path
from . import views

urlpatterns = [
    path('', views.libro_list, name='libro_list'),                # Listar libros
    path('nuevo/', views.libro_create, name='libro_create'),      # Crear libro
    path('editar/<int:pk>/', views.libro_update, name='libro_update'),  # Editar libro
    path('eliminar/<int:pk>/', views.libro_delete, name='libro_delete'),  # Eliminar libro
]
