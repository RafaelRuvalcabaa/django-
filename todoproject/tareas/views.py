from django.shortcuts import render,redirect, get_object_or_404
from .models import Tarea
# Create your views here.
def lista_tareas(request): 
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        if titulo:
            Tarea.objects.create(titulo=titulo)
        return redirect('lista_tareas')
    tareas = Tarea.objects.all().order_by('-fecha_creacion')
    return render(request, 'tareas/lista.html', {'tareas': tareas})

def completar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect('lista_tareas')

def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    return redirect('lista_tareas')