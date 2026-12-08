"""
Test de API: ciclo de vida de un post en JSONPlaceholder (POST -> PATCH -> DELETE).
"""
import logging

import pytest
from faker import Faker

from utils.api_config import BASE_URL_JSONPLACEHOLDER, TIMEOUT_API

logger = logging.getLogger(__name__)
fake = Faker()  # genera datos de prueba aleatorios (títulos, textos)

# JSONPlaceholder acepta las escrituras pero NO guarda nada: un GET posterior daría 404.
# Por eso el ciclo se valida con lo que devuelve cada respuesta, sin releer el recurso.
API_SIMULADA = True
TIEMPO_MAXIMO_RESPUESTA = 5  # segundos
TITULO_ACTUALIZADO = "Título actualizado por QA"


@pytest.mark.api
@pytest.mark.e2e
def test_ciclo_de_vida_post(api_posts):
    """Crea un post (POST), cambia su título (PATCH) y lo borra (DELETE)."""
    url_posts = f"{BASE_URL_JSONPLACEHOLDER}/posts"

    # 1. POST: crear un post con datos aleatorios
    titulo = fake.sentence(nb_words=4)
    cuerpo = fake.paragraph()
    respuesta = api_posts.post(
        url_posts, json={"title": titulo, "body": cuerpo, "userId": 1}, timeout=TIMEOUT_API
    )
    logger.info("POST /posts -> %s en %.2fs", respuesta.status_code, respuesta.elapsed.total_seconds())

    assert respuesta.status_code == 201, f"POST: código {respuesta.status_code}: {respuesta.text}"
    assert respuesta.elapsed.total_seconds() < TIEMPO_MAXIMO_RESPUESTA, "POST demasiado lento"
    creado = respuesta.json()
    # esquema: las claves esperadas están presentes
    for clave in ("id", "title", "body", "userId"):
        assert clave in creado, f"POST: falta la clave '{clave}' en {creado}"
    # tipos
    assert isinstance(creado["id"], int), f"El id no es un entero: {creado['id']!r}"
    assert isinstance(creado["title"], str)
    # contenido: la API repite lo que enviamos
    assert creado["title"] == titulo
    assert creado["body"] == cuerpo
    post_id = creado["id"]  # lo usamos en los pasos siguientes
    logger.info("Post creado con id %s", post_id)

    # 2. PATCH: actualizar solo el título
    respuesta = api_posts.patch(
        f"{url_posts}/{post_id}", json={"title": TITULO_ACTUALIZADO}, timeout=TIMEOUT_API
    )
    logger.info("PATCH /posts/%s -> %s", post_id, respuesta.status_code)

    assert respuesta.status_code == 200, f"PATCH: código {respuesta.status_code}: {respuesta.text}"
    assert respuesta.elapsed.total_seconds() < TIEMPO_MAXIMO_RESPUESTA, "PATCH demasiado lento"
    actualizado = respuesta.json()
    assert actualizado["title"] == TITULO_ACTUALIZADO, f"Título devuelto: {actualizado['title']!r}"

    # 3. DELETE: borrar el post
    respuesta = api_posts.delete(f"{url_posts}/{post_id}", timeout=TIMEOUT_API)
    logger.info("DELETE /posts/%s -> %s", post_id, respuesta.status_code)

    assert respuesta.status_code == 200, f"DELETE: código {respuesta.status_code}: {respuesta.text}"
    assert respuesta.elapsed.total_seconds() < TIEMPO_MAXIMO_RESPUESTA, "DELETE demasiado lento"

    # 4. En una API real, el recurso borrado ya no existiría; en la simulada no se puede comprobar
    if not API_SIMULADA:
        respuesta = api_posts.get(f"{url_posts}/{post_id}", timeout=TIMEOUT_API)
        assert respuesta.status_code == 404