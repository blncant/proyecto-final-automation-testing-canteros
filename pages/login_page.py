from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # 1. IDENTIDAD DE LA PÁGINA
    # URL de la página de login; si cambia, solo se toca este valor.
    URL = "https://www.saucedemo.com/"

    # 2. LOCATORS (privados y centralizados)
    # Todos los selectores viven acá; si el front cambia, solo se editan estas tuplas.
    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        """3. INYECCIÓN DE DEPENDENCIAS: recibe el WebDriver desde la fixture del conftest.py."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # espera explícita de hasta 10 segundos

    # 4. MÉTODOS DE NAVEGACIÓN Y ACCIÓN
    def abrir(self):
        """Carga la URL de login en el navegador."""
        self.driver.get(self.URL)
        return self  # permite encadenar: login_page.abrir().login_completo(...)

    def completar_usuario(self, usuario: str):
        """Espera que el campo usuario sea visible y escribe el nombre."""
        campo = self.wait.until(EC.visibility_of_element_located(self._USER_INPUT))
        campo.clear()  # limpia antes de escribir
        campo.send_keys(usuario)
        return self

    def completar_clave(self, clave: str):
        """Escribe la contraseña."""
        campo = self.driver.find_element(*self._PASS_INPUT)  # el * desempaqueta la tupla (By.ID, "password")
        campo.clear()
        campo.send_keys(clave)
        return self

    def hacer_clic_login(self):
        """Hace clic en el botón Login."""
        self.driver.find_element(*self._LOGIN_BUTTON).click()
        return self

    def login_completo(self, usuario, clave):
        """Método de conveniencia: usuario + clave + clic."""
        self.completar_usuario(usuario)
        self.completar_clave(clave)
        self.hacer_clic_login()
        return self

    # 5. MÉTODOS DE VERIFICACIÓN (devuelven booleano o texto, NUNCA hacen assert)
    def esta_error_visible(self) -> bool:
        """Devuelve True si aparece el mensaje de error tras un login fallido."""
        try:
            self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
            return True
        except:
            return False

    def obtener_mensaje_error(self) -> str:
        """Devuelve el texto del mensaje de error, o "" si no hay."""
        if self.esta_error_visible():
            return self.driver.find_element(*self._ERROR_MESSAGE).text
        return ""