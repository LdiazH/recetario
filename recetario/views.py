from django.shortcuts import render
from .models import Receta
# Create your views here.

RECETAS = [
    Receta(
        nombre= "Spaghetti Carbonara",
        descripcion="Spagetti típico italiano",
        ingredientes= "Spaghetti, huevos, panceta, queso parmesano, pimienta",
        instrucciones= "Cocinar la pasta. Mezclar con huevos y queso. Añadir panceta frita."
    ),
    Receta(
        nombre="Tacos de Pollo",
        descripcion="Deliciosos taquitos de pollo",
        ingredientes="Tortillas, pollo, lechuga, tomate, salsa",
        instrucciones="Cocinar pollo, armar tacos con ingredientes."
    ),
]

#inicio

def home(request):
    return render(request, 'home.html') # enviar lista de recetas

#def contacto(request):
    return render(request, 'contacto.html')

#def detalle_receta(request):
    return render(request, 'detalle.html')