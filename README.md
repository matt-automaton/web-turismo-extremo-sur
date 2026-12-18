# Turismo Extremo Sur — Plataforma Web en Django

![CI](https://github.com/matt-automaton/web-turismo-extremo-sur/actions/workflows/ci.yml/badge.svg)

Aplicación web desarrollada en **Django** para la gestión de clientes potenciales, casos de atención y portales diferenciados por rol (`worker` / `customer`) para **Turismo Extremo Sur**.

Originalmente desarrollado como proyecto académico de Ingeniería en Informática (Duoc UC) y refactorizado con buenas prácticas de seguridad, configuración por variables de entorno, pruebas automatizadas, contenedorización con Docker + PostgreSQL e integración continua (CI).

## Características principales

- **Autenticación y roles de usuario**: Registro e inicio de sesión con `UserProfile` (`worker` y `customer`) y redirección automática al dashboard correspondiente.
- **Gestión de clientes potenciales (CRUD)**: Registro, listado, edición y eliminación de clientes (`ClientePotencial` con validación de RUT único, contacto y correo).
- **Gestión de casos de atención**: Registro y seguimiento de consultas asociadas a clientes (`Caso`).
- **Panel administrativo**: Configuración de `ModelAdmin` con búsqueda y filtros para `ClientePotencial` y `Caso`.
- **Seguridad y configuración**: Rutas administrativas/operativas protegidas con `@login_required`, manejo seguro de `404` con `get_object_or_404` y configuración desacoplada mediante variables de entorno.

## Stack tecnológico

- **Backend**: Python 3.12, Django 5.0.6, Gunicorn
- **Base de datos**: PostgreSQL 16 (producción / Docker) y SQLite (desarrollo local / tests)
- **Frontend**: Django Templates, HTML5, CSS3, Bootstrap 4, JavaScript
- **Infraestructura & CI**: Docker, Docker Compose, GitHub Actions

## Estructura del proyecto

```text
turismo_extremo_sur/
├── .github/workflows/ci.yml   # Pipeline CI (check + test suite)
├── clientes/                  # App principal (modelos, vistas, forms, urls, tests)
│   ├── migrations/
│   ├── static/main_page/      # CSS, JS e imágenes
│   └── templates/             # Plantillas HTML (clientes y main_page)
├── turismo_extremo_sur/       # Configuración del proyecto (settings, urls, wsgi/asgi)
├── .env.example               # Variables de entorno de ejemplo
├── Dockerfile
├── docker-compose.yml         # Servicios web + PostgreSQL 16
├── manage.py
└── requirements.txt
```

## Ejecución local (sin Docker)

1. Crear y activar un entorno virtual:

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Aplicar migraciones y levantar el servidor de desarrollo (usa SQLite por defecto si `DB_ENGINE` no está definido):

```bash
python manage.py migrate
python manage.py runserver
```

4. Acceder en el navegador a `http://127.0.0.1:8000/`.

## Ejecución con Docker y PostgreSQL

```bash
docker compose up --build
```

Esto levantará PostgreSQL 16 (`db`), ejecutará las migraciones automáticamente y expondrá la aplicación en `http://localhost:8000/`.

## Pruebas automatizadas

La suite de pruebas en `clientes/tests.py` cubre modelos, señales de perfil de usuario, rutas públicas, control de acceso (`@login_required`), redirección por roles y operaciones CRUD:

```bash
python manage.py check
python manage.py test clientes
```
