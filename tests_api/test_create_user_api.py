"""
Tests de API: creación de usuarios en ReqRes (parametrizado).
"""
import logging
from datetime import datetime, timezone

import pytest

from utils.api_config import BASE_URL_REQRES, TIMEOUT_API

logger = logging.getLogger(__name__)

USUARIOS_NUEVOS = [
    ("Ana Gomez", "QA Engineer"),
    ("Luis Perez", "Developer"),
    ("Marta Diaz", "Product Owner"),
]


@pytest.mark.api
@pytest.mark.parametrize("nombre, trabajo", USUARIOS_NUEVOS)
def test_crear_usuario_api(api_reqres, nombre, trabajo):
    """POST /users devuelve 201, repite los datos enviados y trae createdAt del año actual."""
    respuesta = api_reqres.post(
        f"{BASE_URL_REQRES}/users",
        json={"name": nombre, "job": trabajo},
        timeout=TIMEOUT_API,
    )
    logger.info("POST /users (%s) -> %s", nombre, respuesta.status_code)

    assert respuesta.status_code == 201, (
        f"Código esperado 201, obtenido {respuesta.status_code}: {respuesta.text}"
    )

    cuerpo = respuesta.json()
    assert cuerpo["name"] == nombre, f"Nombre devuelto: {cuerpo.get('name')}"
    assert cuerpo["job"] == trabajo, f"Trabajo devuelto: {cuerpo.get('job')}"
    assert "id" in cuerpo, f"La respuesta no trae 'id': {cuerpo}"

    anio_actual = str(datetime.now(timezone.utc).year)
    assert anio_actual in cuerpo["createdAt"], (
        f"createdAt no incluye el año {anio_actual}: {cuerpo['createdAt']}"
    )