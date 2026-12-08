import os

from dotenv import load_dotenv

load_dotenv()  # lee el archivo .env de la raíz y carga sus variables

BASE_URL_REQRES = "https://reqres.in/api"
BASE_URL_JSONPLACEHOLDER = "https://jsonplaceholder.typicode.com"
TIMEOUT_API = 10  # segundos máximos de espera por respuesta


def obtener_api_key():
    """Lee la clave de ReqRes desde la variable de entorno REQRES_API_KEY
    (que viene del archivo .env). Devuelve "" si no existe."""
    return os.environ.get("REQRES_API_KEY", "")