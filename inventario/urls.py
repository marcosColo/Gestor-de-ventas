from django.urls import path
from . import views

urlpatterns = [
    path('inventario/', views.inventario),
    path('inventario/guardarproducto/', views.guardarproducto),
    path('inventario/agregar/', views.formulario),
    path('inventario/edicion/<codigo>', views.edicion),
    path('inventario/editar/', views.editar),
    path('inventario/eliminar/<codigo>', views.eliminar),
]