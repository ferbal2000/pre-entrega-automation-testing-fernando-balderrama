from utils.pausas import pausar
from pages.pagina_login import PaginaLogin
from pages.pagina_inventario import PaginaInventario

from config import (
    USUARIO_VALIDO,
    CONTRASENA_VALIDA,
    TIEMPO_PAUSA_FINAL
)

def test_login_exitoso(driver):
    # Crear el objeto que representa la página de login
    pagina_login = PaginaLogin(driver)

    # Abrir la página e iniciar sesión
    pagina_login.abrir()
    pagina_login.iniciar_sesion(USUARIO_VALIDO, CONTRASENA_VALIDA)

    # Crear el objeto página de inventario
    pagina_inventario = PaginaInventario(driver)

    # Esperar que el inventario esté disponible
    pagina_inventario.esperar_carga()

    # Validar que se haya redirigido al inventario.
    assert "/inventory.html" in driver.current_url, (
        "El login falló: no se redirigió al inventario"
    )

    assert pagina_inventario.obtener_titulo() == "Products", (
        "El título de la página no es Products"
    )

    # Validar el logo Swag Labs
    assert pagina_inventario.obtener_logo() == "Swag Labs", (
        "El texto del logo no es Swag Labs"
    )

    # Para observar las acciones en el browser.
    # Si se ejecuta en modo headless, cambiar a False MODO_VISUAL en config.py
    pausar(TIEMPO_PAUSA_FINAL)
