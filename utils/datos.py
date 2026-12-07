"""
utils/datos.py: lee los archivos de datos (CSV y JSON) y los entrega
en el formato que necesita pytest.mark.parametrize.
"""
import csv
import json
import logging
import os

logger = logging.getLogger(__name__)

# Raíz del proyecto, calculada a partir de la ubicación de ESTE archivo.
# Así las rutas funcionan sin importar desde qué carpeta ejecutes pytest.
RAIZ_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_LOGIN_CSV = os.path.join(RAIZ_PROYECTO, "datos", "login.csv")
RUTA_PRODUCTOS_JSON = os.path.join(RAIZ_PROYECTO, "datos", "productos.json")


def leer_csv_login(ruta_archivo=RUTA_LOGIN_CSV):
    """Lee el CSV de credenciales de login.

    Devuelve una lista de tuplas (usuario, clave, debe_funcionar, descripcion),
    lista para pytest.mark.parametrize.
    """
    casos = []
    with open(ruta_archivo, newline="", encoding="utf-8") as archivo:
        # DictReader usa la primera fila como nombres de columna
        for fila in csv.DictReader(archivo):
            casos.append((
                fila["usuario"],
                fila["clave"],
                fila["debe_funcionar"].strip().lower() == "true",  # texto -> booleano
                fila["descripcion"],
            ))
    logger.info("Casos de login leídos desde %s: %d", ruta_archivo, len(casos))
    return casos


def leer_json_productos(ruta_archivo=RUTA_PRODUCTOS_JSON):
    """Lee el JSON de productos y devuelve una lista de diccionarios
    con las claves "nombre" y "precio"."""
    with open(ruta_archivo, encoding="utf-8") as archivo:
        productos = json.load(archivo)
    logger.info("Productos leídos desde %s: %d", ruta_archivo, len(productos))
    return productos