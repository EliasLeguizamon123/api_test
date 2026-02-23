"""
main.py — Punto de entrada de la aplicación FastAPI.

Configura la app, registra los routers y habilita CORS.
Para iniciar el servidor:

    uvicorn app.main:app --reload --port 8000

Documentación interactiva disponible en:
    http://localhost:8000/docs   (Swagger UI)
    http://localhost:8000/redoc (ReDoc)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, users, dashboard
# ---------------------------------------------------------------------------
# Configuración de la aplicación
# ---------------------------------------------------------------------------
app = FastAPI(
    title="BiometricPro API",
    description=(
        "API de prueba para BiometricPro. Datos hardcodeados en memoria, "
        "sin conexión a base de datos.\n\n"
        "## Flujo de uso\n"
        "1. Llamar a `POST /login` con las credenciales para obtener el token.\n"
        "2. Usar el token en el header `Authorization: Bearer <token>` para acceder a `/me` y `/dashboard`.\n\n"
        "## Credenciales de prueba\n"
        "- **Email**: `admin@biometricpro.io`\n"
        "- **Password**: `admin123`"
    ),
    version="1.0.0",
    contact={
        "name": "BiometricPro",
        "email": "dev@biometricpro.io",
    },
    license_info={
        "name": "MIT",
    },
)

# ---------------------------------------------------------------------------
# Middleware CORS — permite consumo desde cualquier frontend local
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Registro de routers
# ---------------------------------------------------------------------------
app.include_router(auth.router, tags=["Auth"])
app.include_router(users.router, tags=["Usuarios"])
app.include_router(dashboard.router, tags=["Dashboard"])


# ---------------------------------------------------------------------------
# Health check (opcional pero útil)
# ---------------------------------------------------------------------------
@app.get("/", tags=["Ping"], summary="Ping to API", description="Verifica que la API esté en funcionamiento.")
def root():
    """Retorna el estado de la API."""
    return {"status": "ok", "message": "Pong"}
