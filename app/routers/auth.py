"""
routers/auth.py — Endpoint de autenticación.

POST /login
  - Valida email y contraseña contra las credenciales hardcodeadas.
  - Devuelve un token estático de tipo bearer.
  - No se conecta a ninguna base de datos.
"""

from fastapi import APIRouter, HTTPException, status
from app.schemas import LoginRequest, TokenResponse
from app import data

router = APIRouter()


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Autenticación de usuario",
    description=(
        "Autentica al usuario con email y contraseña. "
        "Si las credenciales son correctas, devuelve un token de acceso que debe "
        "incluirse en todas las rutas protegidas usando el header: "
        "`Authorization: Bearer <token>`"
    ),
    responses={
        200: {
            "description": "Login exitoso. Devuelve el token de acceso.",
            "content": {
                "application/json": {
                    "example": {
                        "access_token": "biopro-token-8f4d2a1c9e7b3f6d",
                        "token_type": "bearer",
                    }
                }
            },
        },
        401: {
            "description": "Credenciales incorrectas.",
            "content": {
                "application/json": {
                    "example": {"detail": "Email o contraseña incorrectos."}
                }
            },
        },
    },
    tags=["Auth"],
)
def login(credentials: LoginRequest) -> TokenResponse:
    """
    Autentica al usuario y devuelve un token de acceso.

    - **email**: debe ser `admin@biometricpro.io`
    - **password**: debe ser `admin123`
    """
    if credentials.email != data.VALID_EMAIL or credentials.password != data.VALID_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos.",
        )

    return TokenResponse(access_token=data.STATIC_TOKEN, token_type="bearer")
