from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import TIEMPO_ESPERA


class PaginaInventario:

    # Localizador del título de la página
    TITULO = (By.CLASS_NAME, "title")
    LOGO = (By.CLASS_NAME, "app_logo")

    # Elementos del catálogo
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")

    # Elementos de navegación
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    FILTRO_ORDENAMIENTO = (By.CLASS_NAME, "product_sort_container")

    # Elementos del carrito
    BOTON_AGREGAR = (By.CSS_SELECTOR, "button.btn_inventory")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    LINK_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        # Guardar el navegador y configurar la espera
        self.driver = driver
        self.espera = WebDriverWait(driver, TIEMPO_ESPERA)

    def esperar_carga(self):
        # Esperar la navegación al inventario
        self.espera.until(
            EC.url_contains("/inventory.html")
        )

        # Esperar que el título esté visible
        self.espera.until(
            EC.visibility_of_element_located(self.TITULO)
        )

    def obtener_titulo(self):
        # Obtener el texto del título
        titulo = self.driver.find_element(*self.TITULO)
        return titulo.text

    def obtener_logo(self):
        # Esperar que el logo esté visible
        logo = self.espera.until(
            EC.visibility_of_element_located(self.LOGO)
        )

        return logo.text

    def obtener_productos(self):
        # Esperar hasta que aparezca al menos un producto visible
        productos = self.espera.until(
            EC.visibility_of_any_elements_located(self.PRODUCTOS)
        )

        return productos


    def obtener_nombre_primer_producto(self):
        # Obtener el primer producto del catálogo
        primer_producto = self.obtener_productos()[0]

        # Buscar el nombre dentro del producto
        nombre = primer_producto.find_element(
            *self.NOMBRE_PRODUCTO
        )

        return nombre.text


    def obtener_precio_primer_producto(self):
        # Obtener el primer producto del catálogo
        primer_producto = self.obtener_productos()[0]

        # Buscar el precio dentro del producto
        precio = primer_producto.find_element(
            *self.PRECIO_PRODUCTO
        )

        return precio.text


    def menu_esta_visible(self):
        # Comprobar si el botón del menú está visible
        menu = self.driver.find_element(*self.BOTON_MENU)
        return menu.is_displayed()


    def filtro_esta_visible(self):
        # Comprobar si el filtro está visible
        filtro = self.driver.find_element(*self.FILTRO_ORDENAMIENTO)
        return filtro.is_displayed()


    def agregar_primer_producto(self):
        # Obtener el primer producto del catálogo
        primer_producto = self.obtener_productos()[0]

        # Buscar botón y clickear para agregarlo al carrito
        boton_agregar = primer_producto.find_element(
            *self.BOTON_AGREGAR
        )
        boton_agregar.click()


    def obtener_cantidad_carrito(self):
        # Buscar el contador del carrito
        contadores = self.driver.find_elements(
            *self.CONTADOR_CARRITO
        )

        # Si no existe el contador, el carrito está vacío
        if len(contadores) == 0:
            return 0

        return int(contadores[0].text)


    def ir_al_carrito(self):
        # Abrir el carrito de compras
        link_carrito = self.driver.find_element(
            *self.LINK_CARRITO
        )
        link_carrito.click()
