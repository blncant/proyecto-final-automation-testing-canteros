import logging

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class CartPage:
    # LOCATORS
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT_BUTTON = (By.ID, "checkout")
    _CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Verificar que estamos en la página correcta
        self.wait.until(EC.url_contains("cart.html"))
        # SauceDemo cambia la URL antes de dibujar el carrito: esperamos un elemento
        # que solo existe en el carrito (el botón Checkout) para saber que ya cargó
        self.wait.until(EC.visibility_of_element_located(self._CHECKOUT_BUTTON))
        logger.info("Página del carrito cargada")

    def obtener_productos_en_carrito(self):
        """Devuelve la lista de elementos de producto que hay en el carrito."""
        return self.driver.find_elements(*self._CART_ITEMS)

    def obtener_nombres_productos(self):
        """Devuelve los nombres (texto) de todos los productos del carrito.

        Si la página se redibuja mientras se lee (StaleElementReferenceException),
        vuelve a buscar y a leer todo desde cero, hasta 10 segundos.
        """
        espera = WebDriverWait(
            self.driver, 10, ignored_exceptions=[StaleElementReferenceException]
        )
        nombres = espera.until(
            lambda driver: ([e.text for e in driver.find_elements(*self._ITEM_NAMES)],)
        )[0]
        logger.info("Productos en el carrito: %s", nombres)
        return nombres

    def continuar_comprando(self):
        """Vuelve al inventario y devuelve la InventoryPage."""
        logger.info("Volviendo al inventario (Continue Shopping)")
        self.driver.find_element(*self._CONTINUE_SHOPPING).click()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)

    def proceder_checkout(self):
        """Inicia el checkout. Por ahora devuelve self; cuando exista CheckoutPage, devolverá esa."""
        logger.info("Iniciando el checkout")
        self.driver.find_element(*self._CHECKOUT_BUTTON).click()
        return self