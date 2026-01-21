from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls import handler404, handler500
from django.conf.urls.static import static
from django.views.static import serve
from tienda.views import *

handler404= error_404
handler500= error_500

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path('somos/', somos, name='somos'),
    path('buscar/', busqueda, name='buscar'),
    path('filtrar/', filtrar, name='filtrar'),
    path('contacto/', contacto, name='contacto'),
    path('registro/', usuario_nuevo, name='registro'),
    path('ingresar/', ingresar, name='ingresar'),
    path('privado/', privado, name='privado'),
    path('salir/', salir, name='salir'),

    path('media/<path:path>', serve, {
        'document_root': settings.MEDIA_ROOT,
    }),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)