📦 Gestor de Productos – Django (CRUD Completo + PostgreSQL/MySQL)

Aplicación web desarrollada con Django que permite gestionar productos, categorías, etiquetas y detalles asociados.
Incluye autenticación, panel administrativo, vistas CRUD y conexión a base de datos relacional.


✨ Características

✔ CRUD completo de Productos
✔ Gestión de Categorías (1 categoría → muchos productos)
✔ Gestión de Etiquetas (relación muchos a muchos)
✔ Detalles del Producto (relación uno a uno)
✔ Panel administrativo de Django (/admin/)
✔ Autenticación de usuarios (login/logout)
✔ Vistas protegidas con login_required
✔ Formularios con Django Forms
✔ Plantillas con Bootstrap
✔ Consultas ORM básicas y avanzadas
✔ Ejemplos con filter(), exclude(), annotate() y raw()

🛠 Tecnologías Utilizadas

Python 3.13.5

Django 5.2.8

PostgreSQL

HTML5 + CSS3 + Bootstrap 5

Django ORM

pgAdmin 

📂 Estructura del Proyecto
tienda/
│ manage.py
│ requirements.txt
│
├── tienda/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
└── productos/
    ├── admin.py
    ├── models.py
    ├── forms.py
    ├── views.py
    ├── urls.py
    ├── migrations/
    └── templates/
         ├── base.html
         ├── index.html
         ├── productos/
         ├── categorias/
         ├── etiquetas/
         └── registrO/

⚙️ Instalación y Ejecución
1️⃣ Clonar repositorio
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo

2️⃣ Crear entorno virtual
Windows:
python -m venv venv
venv\Scripts\activate

Linux/macOS:
python3 -m venv venv
source venv/bin/activate

3️⃣ Instalar dependencias

pip install django psycopg2-binary mysqlclient

🗄 Configuración Base de Datos
PostgreSQL:

En settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'tienda_db',
        'USER': 'tienda_user',
        'PASSWORD': 'skillnest',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

MySQL (opción alternativa):
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'tienda_db',
        'USER': 'tienda_user',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

🚀 Migraciones y Superusuario
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

▶️ Ejecutar la aplicación
python manage.py runserver


Abrir en el navegador:

Inicio: http://127.0.0.1:8000/

Productos: http://127.0.0.1:8000/productos/

Categorías: http://127.0.0.1:8000/categorias/

Etiquetas: http://127.0.0.1:8000/etiquetas/

Admin: http://127.0.0.1:8000/admin/