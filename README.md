# Taller de Django

Aplicación didáctica de películas modernizada para Django 6 y Python 3.12.
Demuestra modelos, rutas con nombre, vistas seguras, plantillas con escape
automático, pruebas y configuración mediante variables de entorno.

## Ejecución local

```bash
python -m venv .venv
python -m pip install -r requirements-dev.txt
set DJANGO_SECRET_KEY=development-only-secret
set DJANGO_DEBUG=true
python manage.py migrate
python manage.py runserver
```

En PowerShell use `$env:DJANGO_SECRET_KEY="development-only-secret"`.

## Verificación

```bash
ruff check .
pytest
python manage.py check
```

No use el servidor de desarrollo en producción. Consulte
[SECURITY.md](SECURITY.md) y [CONTRIBUTING.md](CONTRIBUTING.md).
