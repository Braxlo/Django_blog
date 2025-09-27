# Mi Blog Personal con Django

Un mini blog personal desarrollado con Django que incluye todas las funcionalidades básicas para crear, editar, visualizar y eliminar posts.

## Características

- ✅ **Listado de posts** en la página principal con paginación
- ✅ **Páginas individuales** para cada post
- ✅ **Formularios de creación y edición** de posts
- ✅ **Sistema de autenticación** integrado
- ✅ **Subida de imágenes** para los posts
- ✅ **Diseño responsive** con Bootstrap 5
- ✅ **Interfaz moderna** con Font Awesome icons
- ✅ **Panel de administración** de Django

## Instalación

### 1. Clonar el repositorio
```bash
git clone <tu-repositorio>
cd blog
```

### 2. Crear entorno virtual
```bash
python -m venv venv
```

### 3. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar la base de datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear superusuario
```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor
```bash
python manage.py runserver
```

## Uso

1. **Acceder al blog**: Ve a `http://127.0.0.1:8000/`
2. **Iniciar sesión**: Haz clic en "Iniciar Sesión" o ve a `/admin/login/`
3. **Crear posts**: Una vez autenticado, podrás crear nuevos posts
4. **Editar posts**: Solo puedes editar tus propios posts
5. **Panel de administración**: Accede a `/admin/` para gestión avanzada

## Estructura del Proyecto

```
blog/
├── blog/                 # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py      # Configuración de Django
│   ├── urls.py          # URLs principales
│   ├── wsgi.py
│   └── asgi.py
├── posts/               # Aplicación de posts
│   ├── __init__.py
│   ├── admin.py         # Configuración del admin
│   ├── apps.py
│   ├── forms.py         # Formularios
│   ├── models.py        # Modelos de datos
│   ├── urls.py          # URLs de la app
│   └── views.py         # Vistas
├── templates/           # Templates HTML
│   ├── base.html
│   └── posts/
│       ├── post_list.html
│       ├── post_detail.html
│       ├── post_form.html
│       └── post_confirm_delete.html
├── static/              # Archivos estáticos
│   └── css/
│       └── style.css
├── media/               # Archivos subidos por usuarios
├── manage.py
└── requirements.txt
```

## Funcionalidades Detalladas

### Modelo Post
- **Título**: Campo de texto para el título del post
- **Contenido**: Campo de texto largo para el contenido
- **Autor**: Relación con el modelo User de Django
- **Fecha de creación**: Timestamp automático
- **Fecha de actualización**: Se actualiza automáticamente
- **Imagen**: Campo opcional para subir imágenes
- **Publicado**: Campo booleano para controlar la visibilidad

### Vistas Implementadas
- `post_list`: Lista todos los posts publicados con paginación
- `post_detail`: Muestra un post individual
- `post_create`: Formulario para crear nuevos posts
- `post_edit`: Formulario para editar posts existentes
- `post_delete`: Confirmación y eliminación de posts

### Características de Seguridad
- Solo los autores pueden editar/eliminar sus propios posts
- Autenticación requerida para crear/editar posts
- Protección CSRF en todos los formularios
- Validación de archivos de imagen

## Personalización

### Cambiar el diseño
Edita el archivo `static/css/style.css` para personalizar los estilos.

### Agregar nuevas funcionalidades
- Comentarios en posts
- Categorías/tags
- Sistema de likes
- Búsqueda de posts
- API REST

## Tecnologías Utilizadas

- **Django 4.2.7**: Framework web de Python
- **Bootstrap 5**: Framework CSS para diseño responsive
- **Font Awesome**: Iconos vectoriales
- **Pillow**: Procesamiento de imágenes
- **SQLite**: Base de datos (por defecto)

## Licencia

Este proyecto está bajo la Licencia MIT. Puedes usarlo libremente para tus proyectos personales o comerciales.
