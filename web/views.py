from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Cliente, Vehiculo, Estacionamiento
from django.utils import timezone

# cantidad maxima
CAPACIDAD_MAXIMA = 45

# home
def home(request):
    return render(request, 'home.html')


# cliente
def cliente_list(request):
    query = request.GET.get('q')
    clientes = Cliente.objects.all()

    if query:
        clientes = clientes.filter(
            Q(nombre__icontains=query) |
            Q(email__icontains=query) |
            Q(telefono__icontains=query)
        )

    return render(request, 'cliente_list.html', {
        'clientes': clientes,
        'query': query
    })


def cliente_create(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nombre=request.POST['nombre'],
            email=request.POST['email'],
            telefono=request.POST['telefono']
        )
        return redirect('cliente_list')

    return render(request, 'cliente_form.html')


def cliente_update(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.nombre = request.POST['nombre']
        cliente.email = request.POST['email']
        cliente.telefono = request.POST['telefono']
        cliente.save()
        return redirect('cliente_list')

    return render(request, 'cliente_form.html', {'cliente': cliente})


def cliente_delete(request, id):
    get_object_or_404(Cliente, id=id).delete()
    return redirect('cliente_list')


# vehiculo
def vehiculo_list(request):
    query = request.GET.get('q')
    vehiculos = Vehiculo.objects.all()

    if query:
        vehiculos = vehiculos.filter(
            Q(placa__icontains=query) |
            Q(modelo__icontains=query) |
            Q(color__icontains=query)
        )

    return render(request, 'vehiculo_list.html', {
        'vehiculos': vehiculos,
        'query': query
    })


def vehiculo_create(request):
    if request.method == 'POST':
        Vehiculo.objects.create(
            placa=request.POST['placa'],
            modelo=request.POST['modelo'],
            color=request.POST['color']
        )
        return redirect('vehiculo_list')

    return render(request, 'vehiculo_form.html')


def vehiculo_update(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)

    if request.method == 'POST':
        vehiculo.placa = request.POST['placa']
        vehiculo.modelo = request.POST['modelo']
        vehiculo.color = request.POST['color']
        vehiculo.save()
        return redirect('vehiculo_list')

    return render(request, 'vehiculo_form.html', {'vehiculo': vehiculo})


def vehiculo_delete(request, id):
    get_object_or_404(Vehiculo, id=id).delete()
    return redirect('vehiculo_list')



# estacionamiento 
def estacionamiento_list(request):
    query = request.GET.get('q')
    datos = Estacionamiento.objects.all()

    # buscador
    if query:
        datos = datos.filter(
            Q(vehiculo__placa__icontains=query) |
            Q(cliente__nombre__icontains=query)
        )

    ocupados = datos.filter(hora_salida__isnull=True).count()

    return render(request, 'estacionamiento_list.html', {
        'estacionamientos': datos,
        'ocupados': ocupados,
        'capacidad': CAPACIDAD_MAXIMA,
        'query': query
    })


def estacionamiento_create(request):
    clientes = Cliente.objects.all()
    vehiculos = Vehiculo.objects.all()
    ocupados = Estacionamiento.objects.filter(hora_salida__isnull=True).count()

    # valida
    if ocupados >= CAPACIDAD_MAXIMA:
        return render(request, 'estacionamiento_list.html', {
            'estacionamientos': Estacionamiento.objects.all(),
            'error': '🚫 Estacionamiento lleno',
            'ocupados': ocupados,
            'capacidad': CAPACIDAD_MAXIMA
        })

    if request.method == 'POST':
        Estacionamiento.objects.create(
            cliente_id=request.POST['cliente'],
            vehiculo_id=request.POST['vehiculo'],
            tarifa=request.POST['tarifa']
        )
        return redirect('estacionamiento_list')

    return render(request, 'estacionamiento_form.html', {
        'clientes': clientes,
        'vehiculos': vehiculos
    })


def estacionamiento_update(request, id):
    est = get_object_or_404(Estacionamiento, id=id)

    if request.method == 'POST':
        if not request.POST.get('hora_salida') and not request.POST.get('tarifa'):
            est.hora_salida = timezone.now()
        else:
            hora_salida = request.POST.get('hora_salida')
            tarifa = request.POST.get('tarifa')
            if hora_salida:
                est.hora_salida = hora_salida
            if tarifa:
                est.tarifa = tarifa

        est.save()
        return redirect('estacionamiento_list')

    return render(request, 'estacionamiento_form.html', {
        'estacionamiento': est,
        'clientes': Cliente.objects.all(),
        'vehiculos': Vehiculo.objects.all()
    })


def estacionamiento_delete(request, id):
    get_object_or_404(Estacionamiento, id=id).delete()
    return redirect('estacionamiento_list')