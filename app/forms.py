from django.shortcuts import render, redirect 
# forms.py
from django import forms
from .models import Pacientes
from .models import Entrevista


class PacienteForm(forms.ModelForm):
    class Meta:
        model = Pacientes
        fields = ['dni_paciente', 'nombre', 'apellido', 'fecha_nacimiento', 'sexo', 'telefono', 'email']
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class EntrevistaForm(forms.ModelForm):
    class Meta:
        model = Entrevista
        fields = '__all__'
