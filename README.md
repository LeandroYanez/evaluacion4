# evaluacion4

API RESTful para la gestión de alumnos y asignaturas por semestre, construida con Django y Django Rest Framework (Evaluación N° IV — Programación Backend TI3041).

## Requisitos

- Python 3.15
- MariaDB
- Dependencias en `requirements.txt`

## Instalación

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

Crear la base de datos `evaluacion4` en MariaDB y configurar el archivo `.env` (tomar como base `.env.example`).

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Endpoints

Autenticación por token (header `Authorization: Token <clave>`).

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/login` | Obtiene token (200), 400 si faltan datos, 401 si credenciales inválidas |
| POST | `/logout` | Elimina el token (202) |
| POST/PUT | `/alumno/crear` | Crea alumno (201 / 400) |
| GET | `/alumnos` | Lista alumnos (200) |
| GET | `/alumno/<id>/asignaturas` | Asignaturas aprobadas del alumno (200 / 404) |
| PATCH | `/alumno/modificar/<id>` | Modifica alumno parcial (200 / 400 / 404) |
| DELETE | `/alumno/eliminar/<id>` | Elimina alumno y sus asignaturas (204 / 404) |
| POST/PUT | `/asignatura/crear` | Crea asignatura (201 / 400) |
| GET | `/asignaturas` | Lista asignaturas (200) |
| PATCH | `/asignatura/modificar/<id>` | Modifica asignatura parcial (200 / 400 / 404) |
| DELETE | `/asignatura/eliminar/<id>` | Elimina asignatura (204 / 404) |

## Seguridad

Se consultó a una herramienta de inteligencia artificial para mejorar la seguridad de la API.

- **Herramienta:** ChatGPT (IA generativa).
- **Prompt:** "¿Cómo puedo mejorar la seguridad de una API REST construida con Django Rest Framework que usa autenticación por token?"

Recomendaciones obtenidas:

1. Guardar `SECRET_KEY` y credenciales de base de datos en variables de entorno, nunca hardcodeadas en el código.
2. Aplicar throttling (limitación de intentos) al endpoint de login para mitigar ataques de fuerza bruta.
3. Usar HTTPS y `DEBUG=False` en producción.
4. Mantener `ALLOWED_HOSTS` restringido a los dominios de la aplicación.

Implementaciones realizadas:

- **Variables de entorno (`.env`):** el `SECRET_KEY` y las credenciales de MariaDB se leen desde variables de entorno con `python-dotenv`. Archivo: `evaluacion4/settings.py` (y `.env`). Motivo: evitar exponer secretos en el repositorio.
- **Throttling en el login:** se limitó el endpoint `/login` a 10 peticiones por minuto mediante `ScopedRateThrottle`. Archivos: `evaluacion4/settings.py` y `alumnos_app/views.py`. Motivo: mitigar fuerza bruta sobre las credenciales.
