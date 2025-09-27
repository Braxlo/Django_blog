from django.contrib import admin
from .models import Post, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'fecha_creacion', 'publicado']
    list_filter = ['publicado', 'fecha_creacion', 'autor']
    search_fields = ['titulo', 'contenido']
    list_editable = ['publicado']
    date_hierarchy = 'fecha_creacion'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['autor', 'post', 'fecha_creacion', 'activo']
    list_filter = ['activo', 'fecha_creacion', 'autor']
    search_fields = ['contenido', 'autor__username', 'post__titulo']
    list_editable = ['activo']
    date_hierarchy = 'fecha_creacion'
