from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import TIEMPO_ESPERA


class PaginaCarrito:

    # Localizadores del carrito
    PRODUCTO_CARRITO = (By.CLASS_NAME, "cart_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        # Guardar el navegador y configurar la espera
        self.driver = driver
        self.espera = WebDriverWait(driver, TIEMPO_ESPERA)

    def esperar_carga(self):
        # Esperar la navegación al carrito
        self.espera.until(
            EC.url_contains("/cart.html")
        )

        # Esperar que aparezca un producto
        self.espera.until(
            EC.visibility_of_element_located(self.PRODUCTO_CARRITO)
        )

    def obtener_nombre_primer_producto(self):
        # Obtener el primer producto del carrito
        producto = self.driver.find_element(*self.PRODUCTO_CARRITO)

        # Buscar su nombre
        nombre = producto.find_element(*self.NOMBRE_PRODUCTO)

        return nombre.text
