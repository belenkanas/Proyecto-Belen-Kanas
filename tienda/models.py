from django.db import models

class Distribuidor(models.Model):
    nombre = models.CharField(max_length=50)
    domicilio= models.CharField(max_length=50)
    ciudad= models.CharField(max_length=50)
    sitioweb = models.URLField()
    correo = models.EmailField()
    telefono = models.CharField(max_length=8)

    class Meta:
        verbose_name_plural = 'Distribuidores'

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    titulo = models.CharField(max_length=50)
    precio= models.FloatField()
    cantidad= models.SmallIntegerField()
    autor = models.CharField(max_length=50, blank = True)
    fotos = models.ImageField(upload_to='', blank=True, null=True)
    TIPO_PROD = { 
        'Manga': 'Manga',
        'Anime': 'Anime',
        'Juegos': 'Juegos'
    }
    tipo = models.CharField(max_length=6, choices=TIPO_PROD, default='Manga')
    descripcion = models.TextField()
    distribuidor = models.ForeignKey(Distribuidor, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo