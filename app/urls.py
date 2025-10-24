
from django.urls import path, include
from app import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path("",views.index, name="index"),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.entrevista_view, name='entrevista'),
    path('turnos/', views.turnos_view, name='turnos'),
    path('pacientes/', views.paciente_list, name='pacientes_list'),
    path('pacientes/nuevo/', views.paciente_create, name='pacientes_create'),
    path('pacientes/editar/<int:pk>/', views.paciente_update, name='pacientes_update'),
    path('pacientes/eliminar/<int:pk>/', views.paciente_delete, name='pacientes_delete'),
]
    

