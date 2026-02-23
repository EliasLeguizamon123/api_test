"""
data.py — Datos hardcodeados en memoria.
Toda la información estática de la API está centralizada aquí.
No se conecta a ninguna base de datos.
"""

# ---------------------------------------------------------------------------
# Credenciales de acceso
# ---------------------------------------------------------------------------
VALID_EMAIL = "admin@biometricpro.io"
VALID_PASSWORD = "admin123"

# Token estático hardcodeado (string simple, siempre el mismo)
STATIC_TOKEN = "biopro-token-8f4d2a1c9e7b3f6d"

# ---------------------------------------------------------------------------
# Perfil del usuario autenticado
# ---------------------------------------------------------------------------
USER_PROFILE = {
    "id": 1,
    "nombre": "Carlos",
    "apellido": "Ramírez",
    "email": "admin@biometricpro.io",
    "telefono": "+54 11 4567-8900",
    "direccion": "Av. Corrientes 1234, CABA, Argentina",
    "empresa": "Biometric Pro S.A.",
    "rol": "Administrador",
    "avatar_url": "https://api.dicebear.com/7.x/avataaars/svg?seed=Carlos",
    "fecha_alta": "2023-01-15",
    "activo": True,
}

# ---------------------------------------------------------------------------
# Datos del dashboard (para charts y KPIs)
# ---------------------------------------------------------------------------
DASHBOARD_DATA = {
    # KPIs principales
    "kpis": {
        "total_usuarios": 1248,
        "usuarios_activos": 1105,
        "usuarios_baja": 143,
        "total_conversaciones": 8734,
        "total_campanas": 42,
        "campanas_activas": 17,
    },

    # Evolución mensual de usuarios (últimos 6 meses) — para line chart
    "usuarios_por_mes": [
        {"mes": "Sep 2024", "activos": 980, "bajas": 95},
        {"mes": "Oct 2024", "activos": 1020, "bajas": 108},
        {"mes": "Nov 2024", "activos": 1065, "bajas": 120},
        {"mes": "Dic 2024", "activos": 1090, "bajas": 130},
        {"mes": "Ene 2025", "activos": 1120, "bajas": 138},
        {"mes": "Feb 2025", "activos": 1105, "bajas": 143},
    ],

    # Conversaciones por mes (últimos 6 meses) — para bar chart
    "conversaciones_por_mes": [
        {"mes": "Sep 2024", "cantidad": 1100},
        {"mes": "Oct 2024", "cantidad": 1320},
        {"mes": "Nov 2024", "cantidad": 1450},
        {"mes": "Dic 2024", "cantidad": 1600},
        {"mes": "Ene 2025", "cantidad": 1530},
        {"mes": "Feb 2025", "cantidad": 1734},
    ],

    # Campañas por estado — para pie/donut chart
    "campanas_por_estado": [
        {"estado": "Activa", "cantidad": 17},
        {"estado": "Pausada", "cantidad": 10},
        {"estado": "Finalizada", "cantidad": 15},
    ],
}
