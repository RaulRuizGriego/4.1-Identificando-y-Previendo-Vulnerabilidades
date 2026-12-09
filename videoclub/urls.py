from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path

from peliculas import views

urlpatterns = [
    path("", lambda request: redirect("buscar")),
    path("admin/", admin.site.urls),
    path("catalogo/", views.buscar, name="buscar"),
]
