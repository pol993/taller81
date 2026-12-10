from django.contrib import admin
from .models import Task


# Esta clase permite que el campo 'created' sea visible (pero solo lectura) en el admin
class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ("created", )

# Registramos el modelo Task y su configuración personalizada
admin.site.register(Task, TaskAdmin)

