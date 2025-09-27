from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Post, Comment
from .forms import PostForm, CommentForm


def is_admin(user):
    """Verifica si el usuario es administrador."""
    return user.is_authenticated and user.is_staff


def post_list(request):
    """Vista para mostrar la lista de posts."""
    posts = Post.objects.filter(publicado=True)
    
    # Paginación
    paginator = Paginator(posts, 6)  # 6 posts por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'posts': page_obj,
        'page_obj': page_obj,
    }
    return render(request, 'posts/post_list.html', context)


def post_detail(request, pk):
    """Vista para mostrar el detalle de un post."""
    post = get_object_or_404(Post, pk=pk, publicado=True)
    comentarios = post.comentarios.filter(activo=True)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = post
            comentario.autor = request.user
            comentario.save()
            messages.success(request, '¡Comentario agregado exitosamente!')
            return redirect('posts:post_detail', pk=post.pk)
    else:
        form = CommentForm()
    
    context = {
        'post': post,
        'comentarios': comentarios,
        'form': form,
    }
    return render(request, 'posts/post_detail.html', context)


@user_passes_test(is_admin)
def post_create(request):
    """Vista para crear un nuevo post."""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.save()
            messages.success(request, '¡Post creado exitosamente!')
            return redirect('posts:post_detail', pk=post.pk)
    else:
        form = PostForm()
    
    context = {
        'form': form,
        'title': 'Crear Nuevo Post'
    }
    return render(request, 'posts/post_form.html', context)


@user_passes_test(is_admin)
def post_edit(request, pk):
    """Vista para editar un post existente."""
    post = get_object_or_404(Post, pk=pk, autor=request.user)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Post actualizado exitosamente!')
            return redirect('posts:post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    
    context = {
        'form': form,
        'post': post,
        'title': 'Editar Post'
    }
    return render(request, 'posts/post_form.html', context)


@user_passes_test(is_admin)
def post_delete(request, pk):
    """Vista para eliminar un post."""
    post = get_object_or_404(Post, pk=pk, autor=request.user)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, '¡Post eliminado exitosamente!')
        return redirect('posts:post_list')
    
    context = {
        'post': post,
    }
    return render(request, 'posts/post_confirm_delete.html', context)


def user_login(request):
    """Vista personalizada para login de usuarios."""
    if request.user.is_authenticated:
        return redirect('posts:post_list')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido, {user.username}!')
            return redirect('posts:post_list')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'posts/login.html')


def user_logout(request):
    """Vista personalizada para logout de usuarios."""
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('posts:post_list')
