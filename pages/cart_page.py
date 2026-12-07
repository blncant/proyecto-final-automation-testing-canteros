from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    # LOCATORS
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT_BUTTON = (By.ID, "checkout")
    _CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Verifica que realmente estamos en el carrito; si no, falla acá con un error claro
        self.wait.until(EC.url_contains("cart.html"))

    def obtener_productos_en_carrito(self):
        """Devuelve la lista de elementos de producto que hay en el carrito."""
        return self.driver.find_elements(*self._CART_ITEMS)

    def obtener_nombres_productos(self):
        """Devuelve los nombres (texto) de todos los productos del carrito."""
        elementos_nombre = self.driver.find_elements(*self._ITEM_NAMES)
        return [elemento.text for elemento in elementos_nombre]

    def continuar_comprando(self):
        """Vuelve al inventario y devuelve la InventoryPage."""
        self.driver.find_element(*self._CONTINUE_SHOPPING).click()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)

    def proceder_checkout(self):
        """Inicia el checkout. Por ahora devuelve self; cuando exista CheckoutPage, devolverá esa."""
        self.driver.find_element(*self._CHECKOUT_BUTTON).click()
        return self