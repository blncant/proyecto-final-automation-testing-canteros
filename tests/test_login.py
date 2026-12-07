"""
Tests de login (refactorizados con Page Object Model)
"""
import pytest
import logging

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import esperar_url_contiene

logger = logging.getLogger(__name__)

@pytest.mark.smoke
@pytest.mark.login
def test_login_exitoso(driver, credenciales_validas):
    """Con credenciales válidas se llega al inventario."""
    login_page = LoginPage(driver)
    login_page.abrir().login_completo(
        credenciales_validas["usuario"], credenciales_validas["clave"]
    )

    # Espera explícita a que cargue la página de productos
    esperar_url_contiene(driver, "/inventory.html")
    assert "/inventory.html" in driver.current_url

    # Validación de texto, ahora a través de la page
    inventory_page = InventoryPage(driver)
    assert inventory_page.obtener_titulo() == "Products"
    logger.info("Login exitoso validado")