"""
routers/dashboard.py — Endpoint de estadísticas para el dashboard.

GET /dashboard
  - Requiere autenticación: header Authorization: Bearer <token>
  - Devuelve KPIs y datos para charts (hardcodeados en memoria).
"""

from fastapi import APIRouter, Header
from typing import Annotated
from app.schemas import DashboardResponse, KPIs
from app.routers.users import _verificar_token
from app import data

router = APIRouter()


@router.get(
    "/dashboard",
    response_model=DashboardResponse,
    summary="Estadísticas del dashboard",
    description=(
        "Retorna todos los datos necesarios para renderizar el dashboard: "
        "KPIs principales (usuarios, conversaciones, campañas) y arrays de datos "
        "para construir line charts, bar charts y donut charts. "
        "**Requiere autenticación**: incluir el header `Authorization: Bearer <token>`."
    ),
    responses={
        200: {
            "description": "Datos del dashboard retornados exitosamente.",
        },
        401: {
            "description": "Token ausente o inválido.",
            "content": {
                "application/json": {
                    "example": {"detail": "Token inválido o expirado."}
                }
            },
        },
    },
    tags=["Dashboard"],
)
def get_dashboard(
    authorization: Annotated[str | None, Header(description="Bearer token obtenido en /login")] = None,
) -> DashboardResponse:
    """
    Retorna estadísticas completas para el dashboard.

    Enviar el token en el header:
    ```
    Authorization: Bearer biopro-token-8f4d2a1c9e7b3f6d
    ```

    **Estructura de respuesta:**
    - `kpis`: totales para mostrar en tarjetas (usuarios activos, bajas, conversaciones, campañas)
    - `usuarios_por_mes`: array para line chart (últimos 6 meses)
    - `conversaciones_por_mes`: array para bar chart (últimos 6 meses)
    - `campanas_por_estado`: array para pie/donut chart
    """
    _verificar_token(authorization)

    raw = data.DASHBOARD_DATA
    return DashboardResponse(
        kpis=KPIs(**raw["kpis"]),
        usuarios_por_mes=raw["usuarios_por_mes"],
        conversaciones_por_mes=raw["conversaciones_por_mes"],
        campanas_por_estado=raw["campanas_por_estado"],
    )
