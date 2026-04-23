from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .task import tarea_lenta

def ejecutar_tarea(request):
    tarea_lenta.delay()
    return HttpResponse("Tarea enviada a Celery 🚀")