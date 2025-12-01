

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render, get_object_or_404, redirect
from django.db import connection

from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import (
    ProductoForm,
    CategoriaForm,
    EtiquetaForm,
    DetalleProductoForm
)


def index(request):
    """Página de inicio."""
    return render(request, 'index.html')


# ---------- PRODUCTOS ----------

@login_required
def lista_productos(request):
    productos = Producto.objects.select_related('categoria').prefetch_related('etiquetas')

    # Filtros básicos con ORM
    nombre = request.GET.get('nombre')
    categoria_id = request.GET.get('categoria')

    if nombre:
        productos = productos.filter(nombre__icontains=nombre)

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    # Ejemplo adicional de exclude() 
    productos_sin_baratos = productos.exclude(precio__lt=1)

    categorias = Categoria.objects.all()

    return render(request, 'productos/lista.html', {
        'productos': productos,
        'categorias': categorias,
    })


@login_required
def crear_producto(request):
    if request.method == 'POST':
        form_producto = ProductoForm(request.POST)
        form_detalle = DetalleProductoForm(request.POST)

        if form_producto.is_valid() and form_detalle.is_valid():
            producto = form_producto.save()
            detalle = form_detalle.save(commit=False)
            detalle.producto = producto
            detalle.save()
            return redirect('lista_productos')
    else:
        form_producto = ProductoForm()
        form_detalle = DetalleProductoForm()

    return render(request, 'productos/crear.html', {
        'form_producto': form_producto,
        'form_detalle': form_detalle,
    })


@login_required
def detalle_producto(request, id):
    producto = get_object_or_404(Producto.objects.select_related('categoria'), pk=id)

    detalle = getattr(producto, 'detalle', None)
    return render(request, 'productos/detalle.html', {
        'producto': producto,
        'detalle': detalle,
    })


@login_required
def editar_producto(request, id):
    producto = get_object_or_404(Producto, pk=id)
    detalle, _ = DetalleProducto.objects.get_or_create(producto=producto)

    if request.method == 'POST':
        form_producto = ProductoForm(request.POST, instance=producto)
        form_detalle = DetalleProductoForm(request.POST, instance=detalle)
        if form_producto.is_valid() and form_detalle.is_valid():
            form_producto.save()
            form_detalle.save()
            return redirect('detalle_producto', id=producto.id)
    else:
        form_producto = ProductoForm(instance=producto)
        form_detalle = DetalleProductoForm(instance=detalle)

    return render(request, 'productos/editar.html', {
        'form_producto': form_producto,
        'form_detalle': form_detalle,
        'producto': producto,
    })


@login_required
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, pk=id)
    if request.method == 'POST':
        producto.delete()
        return redirect('lista_productos')
    return render(request, 'productos/eliminar.html', {'producto': producto})


# ---------- CATEGORÍAS ----------

@login_required
def lista_categorias(request):
    # Ejemplo de annotate: contar productos por categoría
    categorias = Categoria.objects.annotate(num_productos=Count('productos'))
    return render(request, 'categorias/lista.html', {'categorias': categorias})


@login_required
def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'categorias/formulario.html', {'form': form})


@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categorias/formulario.html', {'form': form, 'categoria': categoria})


@login_required
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('lista_categorias')
    return render(request, 'categorias/eliminar.html', {'categoria': categoria})


# ---------- ETIQUETAS ----------

@login_required
def lista_etiquetas(request):
    etiquetas = Etiqueta.objects.all()
    return render(request, 'etiquetas/lista.html', {'etiquetas': etiquetas})


@login_required
def crear_etiqueta(request):
    if request.method == 'POST':
        form = EtiquetaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_etiquetas')
    else:
        form = EtiquetaForm()
    return render(request, 'etiquetas/formulario.html', {'form': form})


@login_required
def editar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, pk=id)
    if request.method == 'POST':
        form = EtiquetaForm(request.POST, instance=etiqueta)
        if form.is_valid():
            form.save()
            return redirect('lista_etiquetas')
    else:
        form = EtiquetaForm(instance=etiqueta)
    return render(request, 'etiquetas/formulario.html', {'form': form, 'etiqueta': etiqueta})


@login_required
def eliminar_etiqueta(request, id):
    etiqueta = get_object_or_404(Etiqueta, pk=id)
    if request.method == 'POST':
        etiqueta.delete()
        return redirect('lista_etiquetas')
    return render(request, 'etiquetas/eliminar.html', {'etiqueta': etiqueta})


# ---------- Ejemplo de SQL crudo con raw() ----------

@login_required
def productos_caros_raw(request):
    # ejemplo: productos con precio mayor a 100 usando SQL personalizado
    productos = Producto.objects.raw(
        "SELECT * FROM productos_producto WHERE precio > %s", [100]
    )
    return render(request, 'productos/lista.html', {'productos': productos})
