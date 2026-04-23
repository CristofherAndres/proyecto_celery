import os
from celery import Celery

# Se define la variable de entorno para el módulo de configuración de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto.settings') 

# Se crea una instancia de Celery con el nombre del proyecto
app = Celery('proyecto')

# Se configura Celery para que lea las configuraciones desde el módulo de configuración de Django
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()