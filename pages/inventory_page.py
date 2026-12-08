import logging

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

logger = logging.getLogger(__name__)


class InventoryPage:
    # LOCATORS
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    _SORT_FILTER = (By.CLASS_NAME, "product_sort_container")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        """Devuelve el título de la página (en SauceDemo: "Products")."""
        titulo = self.driver.find_element(*self._TITLE).text
        logger.info("Título de la página de inventario: '%s'", titulo)
        return titulo

    def obtener_productos(self):
        """Devuelve la lista de elementos de producto visibles en el catálogo."""
        return self.driver.find_elements(*self._PRODUCTS)

    def agregar_primer_producto(self):
        """Hace clic en el primer botón "Add to cart" disponible."""
        logger.info("Agregando el primer producto al carrito")
        primer_boton = self.driver.find_elements(*self._ADD_BUTTONS)[0]
        primer_boton.click()
        return self

    def obtener_contador_carrito(self):
        """Devuelve el número del globito del carrito; 0 si no hay globito."""
        try:
            badge = self.driver.find_element(*self._CART_BADGE)
            contador = int(badge.text)
        except:
            contador = 0
        logger.info("Contador del carrito: %s", contador)
        return contador

    def ir_al_carrito(self):
        """Hace clic en el carrito y devuelve la CartPage."""
        logger.info("Yendo al carrito")
        self.driver.find_element(*self._CART_LINK).click()
        # Importación lazy (adentro del método) para evitar dependencias circulares
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def hacer_logout(self):
        """Abre el menú lateral, espera el link de logout, lo clickea y devuelve la LoginPage."""
        logger.info("Cerrando sesión")
        self.driver.find_element(*self._MENU_BUTTON).click()
        logout_link = self.wait.until(EC.element_to_be_clickable(self._LOGOUT_LINK))
        logout_link.click()
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def esta_menu_visible(self) -> bool:
        """Devuelve True si el botón del menú lateral se muestra."""
        return self.driver.find_element(*self._MENU_BUTTON).is_displayed()

    def esta_filtro_visible(self) -> bool:
        """Devuelve True si el desplegable de orden se muestra."""
        return self.driver.find_element(*self._SORT_FILTER).is_displayed()

    def obtener_opciones_filtro(self):
        """Devuelve los textos de las opciones del filtro de orden."""
        filtro = Select(self.driver.find_element(*self._SORT_FILTER))
        return [opcion.text for opcion in filtro.options]

    def obtener_nombre_primer_producto(self) -> str:
        """Devuelve el nombre del primer producto del catálogo."""
        primer_producto = self.obtener_productos()[0]
        return primer_producto.find_element(*self._ITEM_NAME).text

    def obtener_precio_primer_producto(self) -> str:
        """Devuelve el precio (con el $) del primer producto del catálogo."""
        primer_producto = self.obtener_productos()[0]
        return primer_producto.find_element(*self._ITEM_PRICE).text

    def _ejecutar_en_producto(self, nombre: str, accion):
        """Busca el producto por nombre y ejecuta accion(producto).

        Si la página se vuelve a dibujar a mitad de camino (StaleElementReferenceException),
        reintenta desde cero hasta 10 segundos en lugar de fallar.
        """
        def intento(driver):
            for producto in driver.find_elements(*self._PRODUCTS):
                if producto.find_element(*self._ITEM_NAME).text == nombre:
                    return (accion(producto),)  # tupla: cuenta como "verdadero" aunque la acción devuelva None
            return False  # todavía no está: seguir esperando

        espera = WebDriverWait(
            self.driver, 10, ignored_exceptions=[StaleElementReferenceException]
        )
        return espera.until(intento)[0]

    def agregar_producto_por_nombre(self, nombre: str):
        """Agrega al carrito el producto con ese nombre."""
        logger.info("Agregando al carrito el producto '%s'", nombre)
        self._ejecutar_en_producto(
            nombre, lambda producto: producto.find_element(*self._ADD_BUTTONS).click()
        )
        return self

    def obtener_precio_producto(self, nombre: str) -> str:
        """Devuelve el precio (con el $) del producto con ese nombre."""
        return self._ejecutar_en_producto(
            nombre, lambda producto: producto.find_element(*self._ITEM_PRICE).text
        )