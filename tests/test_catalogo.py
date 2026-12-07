"""
Test de navegación y verificación del catálogo de productos (con POM).
"""
import logging

import pytest

logger = logging.getLogger(__name__)


@pytest.mark.catalogo
def test_catalogo_navegacion(driver, usuario_logueado):
    """El catálogo muestra título, productos, menú, filtro y datos del primer producto."""
    inventory_page = usuario_logueado  # la fixture ya hizo login y devolvió la InventoryPage

    # 1. Validar el título de la página
    titulo = inventory_page.obtener_titulo()
    assert titulo == "Products", f"Título inesperado: {titulo}"
    assert driver.title == "Swag Labs", f"Título de pestaña inesperado: {driver.title}"

    # 2. Validar que existan productos visibles
    productos = inventory_page.obtener_productos()
    assert len(productos) > 0, "No se encontraron productos en el catálogo"
    logger.info("Productos encontrados: %d", len(productos))

    # 3. Validar elementos: menú y filtro
    assert inventory_page.esta_menu_visible(), "No se muestra el botón de menú"
    assert inventory_page.esta_filtro_visible(), "No se muestra el filtro de orden"
    assert len(inventory_page.obtener_opciones_filtro()) > 0, "El filtro no tiene opciones"

    # 4. Detallar nombre y precio del primer producto
    nombre = inventory_page.obtener_nombre_primer_producto()
    precio = inventory_page.obtener_precio_primer_producto()
    assert nombre != "", "El primer producto no tiene nombre"
    assert precio.startswith("$"), f"Precio con formato inesperado: {precio}"
    logger.info("Primer producto: %s - %s", nombre, precio)