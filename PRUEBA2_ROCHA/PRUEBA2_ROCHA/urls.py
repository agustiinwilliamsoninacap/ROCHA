from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),  # Inicio vacío
    path('alumnos/', include('alumnos.urls')),  # Todo lo de alumnos bajo /alumnos/
    path('admin/', admin.site.urls),
]
