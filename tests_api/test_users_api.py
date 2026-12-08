"""
Tests de API: listado de usuarios de ReqRes.
"""
import logging

import pytest

from utils.api_config import BASE_URL_REQRES, TIMEOUT_API

logger = logging.getLogger(__name__)

CLAVES_USUARIO = ["id", "email", "first_name", "last_name"]


@pytest.mark.api
def test_listar_usuarios_pagina_1(api_reqres):
    """GET /users?page=1 devuelve 200 y cada usuario trae las claves esperadas."""
    respuesta = api_reqres.get(
        f"{BASE_URL_REQRES}/users", params={"page": 1}, timeout=TIMEOUT_API
    )
    logger.info("GET /users?page=1 -> %s en %.2fs",
                respuesta.status_code, respuesta.elapsed.total_seconds())

    assert respuesta.status_code == 200, f"Código inesperado: {respuesta.status_code}"

    usuarios = respuesta.json()["data"]
    assert len(usuarios) > 0, "La lista de usuarios vino vacía"
    for usuario in usuarios:
        for clave in CLAVES_USUARIO:
            assert clave in usuario, f"Al usuario {usuario} le falta la clave '{clave}'"


@pytest.mark.api
def test_avatar_usuarios_termina_en_jpg(api_reqres):
    """Extra: el avatar de cada usuario es una imagen .jpg."""
    respuesta = api_reqres.get(
        f"{BASE_URL_REQRES}/users", params={"page": 1}, timeout=TIMEOUT_API
    )
    assert respuesta.status_code == 200
    for usuario in respuesta.json()["data"]:
        assert usuario["avatar"].endswith(".jpg"), f"Avatar inesperado: {usuario['avatar']}"