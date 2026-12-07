"""
Tests de carrito con datos externos (datos/productos.json).
"""
import logging

import pytest

from utils.datos import leer_json_productos

logger = logging.getLogger(__name__)

# La fixture usuario_logueado ya está en conftest.py: no hay que definirla de nuevo
PRODUCTOS = leer_json_productos()


@pytest.mark.carrito
@pytest.mark.parametrize(
    "producto",
    PRODUCTOS,
    ids=[p["nombre"].replace(" ", "_") for p in PRODUCTOS],
)
def test_agregar_producto_desde_json(usuario_logueado, producto):
    """Cada producto del JSON se puede agregar al carrito y aparece con su nombre y precio."""
    inventory_page = usuario_logueado
    nombre = producto["nombre"]
    logger.info("Producto a agregar: %s", nombre)

    # El precio del catálogo coincide con el del JSON
    precio = inventory_page.obtener_precio_producto(nombre)
    assert precio == producto["precio"], f"Precio de '{nombre}': esperado {producto['precio']}, obtenido {precio}"

    inventory_page.agregar_producto_por_nombre(nombre)
    contador = inventory_page.obtener_contador_carrito()
    assert contador == 1, f"Contador esperado: 1, obtenido: {contador}"

    cart_page = inventory_page.ir_al_carrito()
    nombres = cart_page.obtener_nombres_productos()
    assert nombres == [nombre], f"Se esperaba [{nombre!r}] y el carrito contiene {nombres}"


@pytest.mark.smoke
@pytest.mark.carrito
def test_carrito_smoke(usuario_logueado):
    """Smoke: la funcionalidad básica del carrito anda."""
    inventory_page = usuario_logueado
    inventory_page.agregar_primer_producto()
    assert inventory_page.obtener_contador_carrito() == 1

    cart_page = inventory_page.ir_al_carrito()
    assert len(cart_page.obtener_productos_en_carrito()) == 1