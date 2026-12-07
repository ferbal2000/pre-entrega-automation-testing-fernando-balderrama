
from config import (
    USUARIO_VALIDO,
    CONTRASENA_VALIDA,
    TIEMPO_PAUSA_FINAL
)

from pages.pagina_login import PaginaLogin
from pages.pagina_inventario import PaginaInventario
from utils.pausas import pausar


def test_verificar_catalogo(driver):
    # Iniciar sesión
    pagina_login = PaginaLogin(driver)
    pagina_login.abrir()
    pagina_login.iniciar_sesion(USUARIO_VALIDO, CONTRASENA_VALIDA)

    # Esperar que se cargue el inventario
    pagina_inventario = PaginaInventario(driver)
    pagina_inventario.esperar_carga()

    # Validar el título
    assert pagina_inventario.obtener_titulo() == "Products", (
        "El título del catálogo no es Products"
    )

    # Validar que existan productos visibles
    productos = pagina_inventario.obtener_productos()

    assert len(productos) > 0, (
        "No se encontraron productos visibles en el catálogo"
    )

    # Obtener y validar nombre y precio del primer producto
    nombre = pagina_inventario.obtener_nombre_primer_producto()
    precio = pagina_inventario.obtener_precio_primer_producto()

    assert nombre, "El primer producto no tiene nombre"
    assert precio, "El primer producto no tiene precio"

    # Mostrar información del primer producto
    print(f"Primer producto: {nombre}")
    print(f"Precio: {precio}")

    # Validar elementos de navegación
    assert pagina_inventario.menu_esta_visible(), (
        "El menú no está visible"
    )

    assert pagina_inventario.filtro_esta_visible(), (
        "El filtro no está visible"
    )

    # Para observar las acciones en el browser.
    # Si se ejecuta en modo headless, cambiar a False MODO_VISUAL en config.py
    pausar(TIEMPO_PAUSA_FINAL)
