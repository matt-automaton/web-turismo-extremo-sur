# Register your models here.
from django.contrib import admin
from .models import ClientePotencial, Caso

@admin.register(ClientePotencial)
class ClientePotencialAdmin(admin.ModelAdmin):
    list_display = ['RUT', 'nombre_completo', 'telefono', 'correo_electronico']
    search_fields = ['nombre_completo', 'correo_electronico']

@admin.register(Caso)
class CasoAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'fecha_creacion', 'respondido']
    list_filter = ['respondido']
    search_fields = ['cliente__nombre_completo']
