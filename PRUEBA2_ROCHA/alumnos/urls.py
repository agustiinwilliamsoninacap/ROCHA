from django.urls import path
from . import views

urlpatterns = [
    path('', views.listado_alumnos, name='listado_alumnos'),          # /alumnos/
    path('nuevo/', views.crear_alumno, name='crear_alumno'),          # /alumnos/nuevo/
    path('editar/<int:pk>/', views.editar_alumno, name='editar_alumno'),
    path('eliminar/<int:pk>/', views.eliminar_alumno, name='eliminar_alumno'),
]
