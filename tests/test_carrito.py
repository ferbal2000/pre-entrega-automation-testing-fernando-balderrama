
from config import (
    USUARIO_VALIDO,
    CONTRASENA_VALIDA,
    TIEMPO_PAUSA_FINAL
)

from pages.pagina_login import PaginaLogin
from pages.pagina_inventario import PaginaInventario
from pages.pagina_carrito import PaginaCarrito
from utils.pausas import pausar


def test_agregar_producto_al_carrito(driver):
    # Iniciar sesión
    pagina_login = PaginaLogin(driver)
    pagina_login.abrir()
    pagina_login.iniciar_sesion(USUARIO_VALIDO, CONTRASENA_VALIDA)

    # Esperar que se cargue el inventario
    pagina_inventario = PaginaInventario(driver)
    pagina_inventario.esperar_carga()

    # Verificar que el carrito esté vacío inicialmente
    cantidad_inicial = pagina_inventario.obtener_cantidad_carrito()

    assert cantidad_inicial == 0, (
        "El carrito debería estar vacío antes de agregar productos"
    )

    # Guardar el nombre del primer producto
    nombre_producto = pagina_inventario.obtener_nombre_primer_producto()

    assert nombre_producto, "El producto no tiene nombre"

    # Agregar el primer producto al carrito
    pagina_inventario.agregar_primer_producto()

    # Verificar que el contador aumentó en una unidad
    cantidad_final = pagina_inventario.obtener_cantidad_carrito()

    assert cantidad_final == cantidad_inicial + 1, (
        f"Se esperaba {cantidad_inicial + 1} producto en el carrito, "
        f"pero aparecen {cantidad_final}"
    )

    # Navegar al carrito
    pagina_inventario.ir_al_carrito()

    # Esperar la carga del carrito
    pagina_carrito = PaginaCarrito(driver)
    pagina_carrito.esperar_carga()

    # Comprobar que el producto agregado esté en el carrito
    nombre_carrito = pagina_carrito.obtener_nombre_primer_producto()

    assert nombre_carrito == nombre_producto, (
        f"Se esperaba '{nombre_producto}', pero aparece '{nombre_carrito}'"
    )

    # Mostrar información del resultado
    print(f"Cantidad inicial de productos en el carrito: {cantidad_inicial}")
    print(f"Producto agregado correctamente: {nombre_carrito}")
    print(f"Cantidad final de productos en el carrito: {cantidad_final}")

    # Para observar las acciones en el browser.
    # Si se ejecuta en modo headless, cambiar a False MODO_VISUAL en config.py
    pausar(TIEMPO_PAUSA_FINAL)
