

# Register your models here.

from django.contrib import admin
from .models import Categoria, Etiqueta, Producto, DetalleProducto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)


class DetalleProductoInline(admin.StackedInline):
    model = DetalleProducto
    can_delete = False


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria')
    list_filter = ('categoria', 'etiquetas')
    search_fields = ('nombre',)
    inlines = [DetalleProductoInline]

