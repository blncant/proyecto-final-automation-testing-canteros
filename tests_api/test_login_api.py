"""
Tests de API: login en ReqRes (parametrizado).
"""
import logging

import pytest

from utils.api_config import BASE_URL_REQRES, TIMEOUT_API

logger = logging.getLogger(__name__)

# Cada caso: (datos que se envían, código esperado, clave que debe venir en la respuesta)
CASOS_LOGIN_API = [
    pytest.param(
        {"email": "eve.holt@reqres.in", "password": "cityslicka"},
        200, "token",
        id="credenciales_validas",
    ),
    pytest.param(
        {"email": "eve.holt@reqres.in"},
        400, "error",
        id="sin_password",
    ),
    pytest.param(
        {"password": "cityslicka"},
        400, "error",
        id="sin_email",
    ),
]


@pytest.mark.api
@pytest.mark.parametrize("datos, codigo_esperado, clave_esperada", CASOS_LOGIN_API)
def test_login_api(api_reqres, datos, codigo_esperado, clave_esperada):
    """POST /login: con datos válidos devuelve 200 y un token; con datos incompletos, 400 y un error."""
    respuesta = api_reqres.post(
        f"{BASE_URL_REQRES}/login", json=datos, timeout=TIMEOUT_API
    )
    logger.info("POST /login %s -> %s", list(datos.keys()), respuesta.status_code)

    assert respuesta.status_code == codigo_esperado, (
        f"Código esperado {codigo_esperado}, obtenido {respuesta.status_code}: {respuesta.text}"
    )

    cuerpo = respuesta.json()
    assert clave_esperada in cuerpo, f"La respuesta no trae '{clave_esperada}': {cuerpo}"
    if codigo_esperado == 200:
        assert cuerpo["token"] != "", "El token vino vacío"