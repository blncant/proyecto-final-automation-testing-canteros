"""
Test de interacción con productos y carrito de compras (con POM).
"""
import logging

import pytest

logger = logging.getLogger(__name__)


@pytest.mark.smoke
@pytest.mark.carrito
def test_agregar_producto_al_carrito(usuario_logueado):
    """Agregar el primer producto actualiza el contador y lo muestra en el carrito."""
    inventory_page = usuario_logueado

    # 1. Guardar el nombre del primer producto antes de agregarlo
    nombre_esperado = inventory_page.obtener_nombre_primer_producto()

    # 2. Agregarlo al carrito
    inventory_page.agregar_primer_producto()
    logger.info("Producto agregado: %s", nombre_esperado)

    # 3. Verificar que el contador del carrito muestre 1
    contador = inventory_page.obtener_contador_carrito()
    assert contador == 1, f"Contador esperado: 1, obtenido: {contador}"

    # 4. Navegar al carrito (devuelve la CartPage)
    cart_page = inventory_page.ir_al_carrito()

    # 5. Verificar que el producto aparezca en el carrito
    items = cart_page.obtener_productos_en_carrito()
    assert len(items) == 1, f"Se esperaba 1 ítem en el carrito, hay {len(items)}"

    nombres_en_carrito = cart_page.obtener_nombres_productos()
    assert nombres_en_carrito == [nombre_esperado], (
        f"Se esperaba '{nombre_esperado}' pero el carrito contiene {nombres_en_carrito}"
    )