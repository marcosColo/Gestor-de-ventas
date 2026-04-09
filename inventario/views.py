from django.shortcuts import render, redirect
from .models import productos

# Create your views here.
def inventario (request):
    producto = productos.objects.all()
    return render(request, 'inventario.html', {"productardo":producto})

def formulario (request):
    return render(request, 'formulario.html')

def guardarproducto (request):
    codigo = request.POST['pro-codigo']
    cantidad = request.POST['pro-cantidad']
    detalle = request.POST['pro-detalle']
    costo = request.POST['pro-costo']
    venta = request.POST['pro-venta']

    producto = productos.objects.create(codigo=codigo, cantidad=cantidad, detalle=detalle, costo=costo, venta=venta)
    return redirect('/')

def edicion (request, codigo):
    product = productos.objects.get(codigo=codigo)
    return render(request, 'edicion.html', {'productardo':product})

def editar (request):
    codigo = request.POST['pro-codigo']
    cantidad = request.POST['pro-cantidad']
    detalle = request.POST['pro-detalle']
    costo = request.POST['pro-costo']
    venta = request.POST['pro-venta']

    product = productos.objects.get(codigo=codigo)
    product.cantidad = cantidad
    product.detalle = detalle
    product.costo = costo
    product.venta = venta
    product.save()

    return redirect('/')  

def eliminar (request, codigo):
    product = productos.objects.get(codigo=codigo)
    product.delete()

    return redirect('/')