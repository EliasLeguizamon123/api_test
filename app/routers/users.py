"""
routers/users.py — Endpoint del perfil de usuario.

GET /me
  - Requiere autenticación: header Authorization: Bearer <token>
  - Devuelve los datos del perfil del usuario autenticado (hardcodeados).
"""

from fastapi import APIRouter, HTTPException, Header, status
from typing import Annotated
from app.schemas import UserProfile
from app import data

router = APIRouter()


def _verificar_token(authorization: str | None) -> None:
    """
    Valida el header Authorization.
    Levanta un 401 si el token es inválido o no fue enviado.
    """
    if authorization is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token no proporcionado. Incluir header: Authorization: Bearer <token>",
            headers={"WWW-Authenticate": "Bearer"},
        )

    partes = authorization.split(" ")
    if len(partes) != 2 or partes[0].lower() != "bearer" or partes[1] != data.STATIC_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado.",
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.get(
    "/me",
    response_model=UserProfile,
    summary="Perfil del usuario autenticado",
    description=(
        "Devuelve los datos del perfil del usuario actualmente autenticado. "
        "**Requiere autenticación**: incluir el header `Authorization: Bearer <token>` "
        "con el token obtenido en `/login`."
    ),
    responses={
        200: {
            "description": "Perfil del usuario retornado exitosamente.",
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
    tags=["Usuarios"],
)
def get_me(
    authorization: Annotated[str | None, Header(description="Bearer token obtenido en /login")] = None,
) -> UserProfile:
    """
    Retorna el perfil del usuario autenticado.

    Enviar el token en el header:
    ```
    Authorization: Bearer biopro-token-8f4d2a1c9e7b3f6d
    ```
    """
    _verificar_token(authorization)
    return UserProfile(**data.USER_PROFILE)
