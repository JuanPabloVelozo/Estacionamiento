from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/nuevo/', views.cliente_create, name='cliente_create'),
    path('clientes/<int:id>/editar/', views.cliente_update, name='cliente_update'),
    path('clientes/<int:id>/eliminar/', views.cliente_delete, name='cliente_delete'),

    path('vehiculos/', views.vehiculo_list, name='vehiculo_list'),
    path('vehiculos/nuevo/', views.vehiculo_create, name='vehiculo_create'),
    path('vehiculos/<int:id>/editar/', views.vehiculo_update, name='vehiculo_update'),
    path('vehiculos/<int:id>/eliminar/', views.vehiculo_delete, name='vehiculo_delete'),

    path('estacionamientos/', views.estacionamiento_list, name='estacionamiento_list'),
    path('estacionamientos/nuevo/', views.estacionamiento_create, name='estacionamiento_create'),
    path('estacionamientos/<int:id>/editar/', views.estacionamiento_update, name='estacionamiento_update'),
    path('estacionamientos/<int:id>/eliminar/', views.estacionamiento_delete, name='estacionamiento_delete'),
]