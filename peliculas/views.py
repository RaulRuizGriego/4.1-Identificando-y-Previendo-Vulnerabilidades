from django.shortcuts import render

from .consultas import buscar_peliculas
from .forms import BusquedaForm


def buscar(request):
    # Sin parámetros en la URL se muestra el formulario limpio (sin errores).
    form = BusquedaForm(request.GET or None)
    resultados = None
    titulo = None

    # MEDIDA 1: validar en el servidor ANTES de tocar la base de datos.
    if form.is_bound and form.is_valid():
        datos = form.cleaned_data
        titulo = datos["titulo"]
        # MEDIDA 2: consulta parametrizada (ver peliculas/consultas.py).
        resultados = buscar_peliculas(titulo, datos["genero"], datos["desde"])

    contexto = {
        "form": form,
        "titulo_buscado": titulo,
        # Texto tal como llegó, incluso si fue rechazado: sirve para comprobar el escapado.
        "texto_recibido": request.GET.get("titulo", ""),
        "resultados": resultados,
    }
    return render(request, "peliculas/buscar.html", contexto)
