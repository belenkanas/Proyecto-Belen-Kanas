from django.contrib import admin
from tienda.models import Distribuidor, Producto

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'precio', 'cantidad', 'tipo', 'cantidad', 'distribuidor')
    search_fields = ('titulo', 'tipo')
    ordering = ('titulo', )

class DistribuidorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'telefono')

admin.site.register(Distribuidor, DistribuidorAdmin)
admin.site.register(Producto, ProductoAdmin)
