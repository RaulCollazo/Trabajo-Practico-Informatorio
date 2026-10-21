# tendencIA

Blog de IA (Django 5.2). Feed de posts con categorías, tags, comentarios y roles de usuario.

## Cómo levantarlo

Requiere Python 3.11–3.13 (no 3.14: Django 5.2 todavía no lo soporta).

```bash
python3.13 -m venv .venv          # o: uv venv --python 3.13 .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver 8000
```

Queda en http://127.0.0.1:8000. La base de datos local es SQLite (`db_local.db`).

Si el stack de ML (quitar fondo de imágenes) lo vas a usar, instalá aparte:

```bash
.venv/bin/pip install -r requirements-ml.txt
```

## URLs útiles

- Feed: http://127.0.0.1:8000/
- Registro: http://127.0.0.1:8000/usuarios/register/
- Login: http://127.0.0.1:8000/usuarios/login/
- Perfil: http://127.0.0.1:8000/usuarios/profile/
- Logout: http://127.0.0.1:8000/usuarios/logout/
- Admin: http://127.0.0.1:8000/admin/

## Usuarios para testear

Administrador (superuser) con todos los permisos:

- user / user

Escritor (puede gestionar posts y comentarios):

- walter / walter1234567

Visitante:

- user / user

> Nota: `CollazoRaul` / `user1234` ya no es válido (ese usuario quedó con rol `lector`).

## Configuración

- `tendencIA/settings/__init__.py` elige el entorno con `DJANGO_ENV`
  (`development` → `local.py`, SQLite; `production` → `production.py`, MySQL vía variables de entorno).
- `tendencIA/settings/local.py` define `ALLOWED_HOSTS` (agregá tu IP si vas a entrar desde
  otro equipo de la red).
- Las variables de entorno se leen de un `.env` en la raíz (requiere `python-dotenv`).
