from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import Alumno
from .forms import AlumnoForm


def listado_alumnos(request):
    q = request.GET.get('q', '').strip()
    alumnos = Alumno.objects.all()
    if q:
        q_rut = q.replace('.', '').upper()
        alumnos = alumnos.filter(
            Q(nombre__icontains=q) |
            Q(rut__icontains=q_rut)
        )
    return render(request, 'listado.html', {'alumnos': alumnos, 'q': q})


def crear_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno ingresado correctamente.')
            return redirect('listado_alumnos')
        messages.error(request, 'Revisa los errores del formulario.')
    else:
        form = AlumnoForm()
    return render(request, 'form.html', {'form': form, 'titulo': 'Ingresar Alumno'})


def editar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno modificado correctamente.')
            return redirect('listado_alumnos')
        messages.error(request, 'Revisa los errores del formulario.')
    else:
        form = AlumnoForm(instance=alumno)
    return render(request, 'form.html', {'form': form, 'titulo': 'Modificar Alumno'})


def eliminar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        alumno.delete()
        messages.success(request, 'Alumno eliminado correctamente.')
        return redirect('listado_alumnos')
    return render(request, 'confirmar_eliminacion.html', {'alumno': alumno})
