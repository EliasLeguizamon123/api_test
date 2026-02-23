# BiometricPro API

API REST simple construida con **FastAPI**. Datos hardcodeados en memoria, sin conexión a DB.

## Setup

```powershell
# Clonar / ubicarse en el directorio
cd f:\taballo_rapido\api_test

# Activar venv
venv\Scripts\activate

# Instalar dependencias (solo la primera vez)
pip install -r requirements.txt

# Arrancar servidor
uvicorn app.main:app --reload --port 8000
```

## Documentación interactiva

| URL | Descripción |
|-----|-------------|
| http://localhost:8000/docs | Swagger UI — probar endpoints directamente |

## Endpoints

### `POST /login` — Autenticarse
```json
// Body:
{ "email": "admin@biometricpro.io", "password": "admin123" }

// Respuesta 200:
{ "access_token": "biopro-token-8f4d2a1c9e7b3f6d", "token_type": "bearer" }
```

### `GET /me` — Perfil del usuario *(requiere token)*
```
Header: Authorization: Bearer biopro-token-8f4d2a1c9e7b3f6d
```

### `GET /dashboard` — Datos del dashboard *(requiere token)*
```
Header: Authorization: Bearer biopro-token-8f4d2a1c9e7b3f6d
```
Devuelve KPIs + datos para line chart, bar chart y donut chart.

## Estructura del proyecto

```
app/
├── main.py          # App FastAPI + CORS + routers
├── data.py          # Todos los datos hardcodeados
├── schemas.py       # Modelos Pydantic (request/response)
└── routers/
    ├── auth.py      # POST /login
    ├── users.py     # GET /me
    └── dashboard.py # GET /dashboard
```
