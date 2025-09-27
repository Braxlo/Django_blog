from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone


class Post(models.Model):
    """Modelo para representar un post del blog."""
    
    titulo = models.CharField(max_length=200, verbose_name="Título")
    contenido = models.TextField(verbose_name="Contenido")
    autor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Autor")
    fecha_creacion = models.DateTimeField(default=timezone.now, verbose_name="Fecha de creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")
    imagen = models.ImageField(upload_to='posts/', blank=True, null=True, verbose_name="Imagen")
    publicado = models.BooleanField(default=True, verbose_name="Publicado")
    
    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = "Post"
        verbose_name_plural = "Posts"
    
    def __str__(self):
        return self.titulo
    
    def get_absolute_url(self):
        """Retorna la URL para ver el detalle del post."""
        return reverse('post_detail', kwargs={'pk': self.pk})
    
    @property
    def resumen(self):
        """Retorna un resumen del contenido (primeros 150 caracteres)."""
        if len(self.contenido) > 150:
            return self.contenido[:150] + "..."
        return self.contenido


class Comment(models.Model):
    """Modelo para representar comentarios en los posts."""
    
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios', verbose_name="Post")
    autor = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Autor")
    contenido = models.TextField(verbose_name="Comentario")
    fecha_creacion = models.DateTimeField(default=timezone.now, verbose_name="Fecha de creación")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        ordering = ['fecha_creacion']
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
    
    def __str__(self):
        return f'Comentario de {self.autor.username} en {self.post.titulo}'
