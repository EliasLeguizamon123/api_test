"""
schemas.py — Modelos Pydantic para request y response bodies.
Define la "forma" de los datos que entran y salen de cada endpoint.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Any


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------

class LoginRequest(BaseModel):
    """Credenciales para autenticarse en la API."""

    email: str = Field(..., example="admin@biometricpro.io", description="Email del usuario")
    password: str = Field(..., example="admin123", description="Contraseña del usuario")


class TokenResponse(BaseModel):
    """Respuesta exitosa del endpoint /login."""

    access_token: str = Field(..., description="Token de acceso que debe enviarse en el header Authorization")
    token_type: str = Field(default="bearer", description="Tipo de token. Siempre 'bearer'")


# ---------------------------------------------------------------------------
# Usuario
# ---------------------------------------------------------------------------

class UserProfile(BaseModel):
    """Datos completos del perfil del usuario autenticado."""

    id: int = Field(..., description="ID único del usuario")
    nombre: str = Field(..., description="Nombre del usuario")
    apellido: str = Field(..., description="Apellido del usuario")
    email: str = Field(..., description="Email corporativo")
    telefono: str = Field(..., description="Teléfono de contacto")
    direccion: str = Field(..., description="Dirección postal")
    empresa: str = Field(..., description="Empresa a la que pertenece")
    rol: str = Field(..., description="Rol dentro del sistema")
    avatar_url: str = Field(..., description="URL del avatar del usuario")
    fecha_alta: str = Field(..., description="Fecha de alta en formato YYYY-MM-DD")
    activo: bool = Field(..., description="Si el usuario está activo en el sistema")


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

class KPIs(BaseModel):
    """Indicadores clave de rendimiento para el encabezado del dashboard."""

    total_usuarios: int = Field(..., description="Total de usuarios registrados")
    usuarios_activos: int = Field(..., description="Usuarios actualmente activos")
    usuarios_baja: int = Field(..., description="Usuarios dados de baja")
    total_conversaciones: int = Field(..., description="Total de conversaciones registradas")
    total_campanas: int = Field(..., description="Total de campañas creadas")
    campanas_activas: int = Field(..., description="Campañas actualmente activas")


class DashboardResponse(BaseModel):
    """Datos completos del dashboard para renderizar charts y KPIs en el frontend."""

    kpis: KPIs = Field(..., description="KPIs principales para mostrar en tarjetas")
    usuarios_por_mes: list[dict[str, Any]] = Field(
        ..., description="Evolución mensual de usuarios activos y bajas (para line chart)"
    )
    conversaciones_por_mes: list[dict[str, Any]] = Field(
        ..., description="Total de conversaciones por mes (para bar chart)"
    )
    campanas_por_estado: list[dict[str, Any]] = Field(
        ..., description="Distribución de campañas por estado (para pie/donut chart)"
    )
