from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse # Opcional: para un mensaje de éxito simple
#from app.forms import EntrevistaForm # Importa la clase de formulario que creaste
from .models import Pacientes, EstadoPacientes   # 👈 Esto es fundamental
from .forms import PacienteForm
from app.forms import PacienteForm, EntrevistaForm

def index(request):
    return render(request, "index.html")

def entrevista_view(request):
    if request.method == 'POST':
        form = EntrevistaForm(request.POST)
        if form.is_valid():
            # Guardás o procesás los datos (más adelante)
            return redirect('gracias')  # o a donde quieras
    else:
        form = EntrevistaForm()

    return render(request, 'index.html', {'form': form})

def dashboard(request):
    return render(request, 'dashboard.html')


def turnos_view(request):
    return render(request, 'turnos.html')

def paciente_list(request):
    pacientes = Pacientes.objects.all()
    context = {
        'pacientes': pacientes
    }
    return render(request, 'pacientes/pacientes_list.html', context)


def paciente_create(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pacientes_list')
    else:
        form = PacienteForm()
    return render(request, 'pacientes/pacientes_form.html', {'form': form})

def paciente_update(request, pk):
    paciente = get_object_or_404(Pacientes, pk=pk)
    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            return redirect('pacientes_list')
    else:
        form = PacienteForm(instance=paciente)
    return render(request, 'pacientes/pacientes_form.html', {'form': form})

def paciente_delete(request, pk):
    paciente = get_object_or_404(Pacientes, dni_paciente=pk)
    if request.method == 'POST':
        paciente.delete()
        return redirect('pacientes_list') 
    
    return render(request, 'pacientes/paciente_confirm_delete.html', {'paciente': paciente})