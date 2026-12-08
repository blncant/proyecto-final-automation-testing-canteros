"""
Fixtures de los tests de API.
"""
import pytest
import requests

from utils.api_config import obtener_api_key


@pytest.fixture(scope="session")
def api_reqres():
    """Sesión de requests con la clave de ReqRes ya incluida en los headers.

    Si falta la variable REQRES_API_KEY, los tests que la usan se saltean
    con un mensaje claro, en lugar de fallar con un 401 confuso.
    """
    api_key = obtener_api_key()
    if not api_key:
        pytest.skip("Falta la variable de entorno REQRES_API_KEY (ver README)")

    sesion = requests.Session()  # reutiliza la conexión y los headers en cada pedido
    sesion.headers.update({"x-api-key": api_key})
    yield sesion
    sesion.close()

@pytest.fixture(scope="session")
def api_posts():
    """Sesión de requests para JSONPlaceholder (no necesita clave de API)."""
    sesion = requests.Session()
    yield sesion
    sesion.close()