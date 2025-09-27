from django import forms
from .models import Post, Comment


class PostForm(forms.ModelForm):
    """Formulario para crear y editar posts."""
    
    class Meta:
        model = Post
        fields = ['titulo', 'contenido', 'imagen', 'publicado']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa el título del post'
            }),
            'contenido': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Escribe el contenido de tu post aquí...'
            }),
            'imagen': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'publicado': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'titulo': 'Título',
            'contenido': 'Contenido',
            'imagen': 'Imagen',
            'publicado': 'Publicar inmediatamente'
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Hacer el campo imagen opcional
        self.fields['imagen'].required = False


class CommentForm(forms.ModelForm):
    """Formulario para crear comentarios."""
    
    class Meta:
        model = Comment
        fields = ['contenido']
        widgets = {
            'contenido': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Escribe tu comentario aquí...'
            })
        }
        labels = {
            'contenido': 'Comentario'
        }
