from django.contrib import admin
from .models import Tarea

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'prioridad', 'vigente', 'fecha_limite', 'fecha_creacion']
    list_filter = ['prioridad', 'vigente']
    search_fields = ['titulo', 'descripcion']