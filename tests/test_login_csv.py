"""
Tests de login con datos externos (datos/login.csv).
"""
import logging

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import leer_csv_login
from utils.helpers import esperar_url_contiene

logger = logging.getLogger(__name__)

# Se leen una sola vez al importar el archivo
CASOS_LOGIN = leer_csv_login()


@pytest.mark.login
@pytest.mark.parametrize(
    "usuario, clave, debe_funcionar, descripcion",
    CASOS_LOGIN,
    ids=[caso[3].replace(" ", "_") for caso in CASOS_LOGIN],  # nombre legible de cada caso
)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar, descripcion):
    """Prueba el login con cada fila del CSV: unas entran al inventario y otras muestran error."""
    logger.info("Caso de login: %s", descripcion)
    login_page = LoginPage(driver)
    login_page.abrir().login_completo(usuario, clave)

    if debe_funcionar:
        esperar_url_contiene(driver, "/inventory.html")
        titulo = InventoryPage(driver).obtener_titulo()
        assert titulo == "Products", f"[{descripcion}] Título inesperado: {titulo}"
    else:
        assert login_page.esta_error_visible(), f"[{descripcion}] No apareció el mensaje de error"
        assert "/inventory.html" not in driver.current_url, (
            f"[{descripcion}] El login no debería haber entrado al inventario"
        )


@pytest.mark.smoke
@pytest.mark.login
def test_login_usuario_valido_smoke(driver, credenciales_validas):
    """Smoke: al menos un login válido funciona."""
    LoginPage(driver).abrir().login_completo(
        credenciales_validas["usuario"], credenciales_validas["clave"]
    )
    esperar_url_contiene(driver, "/inventory.html")
    assert "/inventory.html" in driver.current_url