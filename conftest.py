"""
conftest.py: fixtures compartidas por todos los tests.
Pytest lo encuentra solo; no hay que importarlo.
"""

import base64
import logging
import re
import time

import pytest
import pytest_html
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import CLAVE_VALIDA, USUARIO_VALIDO, capturar_pantalla, esperar_url_contiene

logger = logging.getLogger(__name__)

AUTOR = "BC"


@pytest.fixture(scope="function")
def driver():
    """Entrega un Chrome nuevo a cada test y lo cierra al terminar."""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # descomentar para correr sin ventana (CI/CD)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # Apaga el gestor de contraseñas y el aviso de "contraseña filtrada" de Chrome,
    # que aparece tras el login de SauceDemo y puede interferir con los clics
    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    chrome_options.add_argument("--disable-features=PasswordLeakDetection")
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


def pytest_configure(config):
    """Agrega datos propios al bloque Environment del reporte HTML."""
    config.stash[metadata_key]["Autor"] = AUTOR
    config.stash[metadata_key]["Proyecto"] = "Framework de automatización: SauceDemo (UI) y APIs"


def pytest_html_report_title(report):
    """Título que aparece arriba del reporte HTML."""
    report.title = "Reporte de pruebas automatizadas"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, saca una captura y la incrusta en el reporte HTML."""
    outcome = yield                      # dejamos que pytest arme el resultado del test
    reporte = outcome.get_result()

    # Solo nos interesan las fallas durante la preparación (setup) o el test (call)
    if reporte.when not in ("setup", "call") or not reporte.failed:
        return
    
    # Registramos el motivo de la falla en el log (también para los tests de API)
    logger.error("Test fallido: %s\n%s", item.name, reporte.longreprtext)

    driver = item.funcargs.get("driver")  # los tests de API no usan navegador
    if driver is None:
        return

    nombre = re.sub(r"[^\w\-]+", "_", item.name)  # nombre de archivo sin símbolos raros
    try:
        ruta = capturar_pantalla(driver, nombre)
        with open(ruta, "rb") as archivo:
            imagen = base64.b64encode(archivo.read()).decode()
        extras = getattr(reporte, "extras", [])
        extras.append(pytest_html.extras.png(imagen, "Captura al fallar"))
        reporte.extras = extras
    except Exception as error:
        logger.error("No se pudo adjuntar la captura de %s: %s", item.name, error)