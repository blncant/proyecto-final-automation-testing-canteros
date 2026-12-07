"""
conftest.py: fixtures compartidas por todos los tests.
Pytest lo encuentra solo; no hay que importarlo.
"""
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import CLAVE_VALIDA, USUARIO_VALIDO, esperar_url_contiene


@pytest.fixture(scope="function")
def driver():
    """Entrega un Chrome nuevo a cada test y lo cierra al terminar."""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # descomentar para correr sin ventana (CI/CD)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=Service(), options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(5)  # espera implícita del curso: red de seguridad para find_element

    yield driver  # acá se ejecuta el test; lo de abajo corre cuando el test termina

    time.sleep(1)  # pausa para alcanzar a ver el resultado final
    driver.quit()


@pytest.fixture
def credenciales_validas():
    """Usuario y clave válidos de SauceDemo (vienen de utils/helpers.py)."""
    return {"usuario": USUARIO_VALIDO, "clave": CLAVE_VALIDA}


@pytest.fixture
def usuario_logueado(driver, credenciales_validas):
    """Deja al navegador logueado en el inventario y devuelve la InventoryPage."""
    LoginPage(driver).abrir().login_completo(
        credenciales_validas["usuario"], credenciales_validas["clave"]
    )
    esperar_url_contiene(driver, "/inventory.html")  # esperamos a que cargue el inventario
    return InventoryPage(driver)