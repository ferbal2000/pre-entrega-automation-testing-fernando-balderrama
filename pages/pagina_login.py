from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import TIEMPO_ESPERA
from config import URL_BASE
from conftest import driver


class PaginaLogin:

    # Localizadores de los elementos del formulario
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CONTRASENA = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")

    def __init__(self, driver):
        # Guardar el navegador para utilizarlo en los métodos
        self.driver = driver

        # Configurar la espera
        self.espera = WebDriverWait(driver, TIEMPO_ESPERA)

    def abrir(self):
        # Navegar a la página de login
        self.driver.get(URL_BASE)

    def ingresar_usuario(self, usuario):
        # Esperar que el campo de usuario esté visible
        campo_usuario = self.espera.until(
            EC.visibility_of_element_located(self.CAMPO_USUARIO)
        )

        # Ingresar el nombre de usuario
        campo_usuario.send_keys(usuario)


    def ingresar_contrasena(self, contrasena):
        # Esperar que el campo de contraseña esté visible
        campo_contrasena = self.espera.until(
            EC.visibility_of_element_located(self.CAMPO_CONTRASENA)
        )

        # Ingresar la contraseña
        campo_contrasena.send_keys(contrasena)


    def hacer_click_login(self):
        # Esperar que el botón esté disponible
        boton_login = self.espera.until(
            EC.element_to_be_clickable(self.BOTON_LOGIN)
        )

        # Hacer clic en Login
        boton_login.click()

    def iniciar_sesion(self, usuario, contrasena):
        # Completar el formulario de login
        self.ingresar_usuario(usuario)
        self.ingresar_contrasena(contrasena)

        # Enviar el formulario
        self.hacer_click_login()
