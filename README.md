# Pre-entrega QA Automation - Saucedemo

## Propósito del proyecto
Automatizar con Selenium WebDriver y Python las pruebas de UI del sitio
[saucedemo.com](https://www.saucedemo.com) para el curso. El proyecto aplica el patrón
**Page Object Model (POM)**: cada página del sitio tiene su propia clase en `pages/`, y los
tests solo cuentan lo que el usuario hace, sin selectores ni detalles técnicos.

Los tests son independientes entre sí: una fixture le entrega a cada test un navegador
nuevo y lo cierra al terminar.

## Tecnologías utilizadas
- **Python 3**
- **Pytest**
- **Selenium WebDriver**
- **pytest-html**
- **Git y GitHub**
- **Requests** (pruebas de API)
- **python-dotenv** (carga de la clave de API desde el archivo `.env`)
- **Faker** (datos de prueba aleatorios)
- **pytest-rerunfailures** (reintento automático de tests que fallan)

## Estructura del proyecto
```
├── datos/                  # Datos de prueba externos
│   ├── login.csv           # Casos de login (usuario, clave, resultado esperado)
│   └── productos.json      # Productos del catálogo (nombre y precio)
├── pages/                  # Page Objects (un archivo por página)
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/                  # Tests, escritos con los Page Objects
│   ├── test_login.py
│   ├── test_login_csv.py       # Login parametrizado con datos/login.csv
│   ├── test_catalogo.py
│   ├── test_carrito.py
│   └── test_carrito_json.py    # Carrito parametrizado con datos/productos.json
├── tests_api/              # Tests de API (ReqRes)
│   ├── conftest.py         # Fixture api_reqres (sesión con la clave)
│   ├── test_login_api.py
│   ├── test_users_api.py
│   ├── test_post_lifecycle.py  # Ciclo POST -> PATCH -> DELETE (JSONPlaceholder)
│   └── test_create_user_api.py
├── utils/
│   ├── helpers.py          # Constantes, esperas y capturas
│   ├── api_config.py       # URL base, timeout y lectura de la clave
│   └── datos.py            # Lectura de los archivos CSV y JSON
├── reports/                # Reporte HTML y log de ejecución (se generan al correr)
├── logs/                   # Log de ejecución (se genera al correr)
├── conftest.py             # Fixtures: driver, credenciales_validas, usuario_logueado
├── pytest.ini              # Configuración de pytest y marcadores
├── .env.example
├── requirements.txt
└── README.md
```

## Datos de prueba
Los datos viven en `datos/` y se leen con `utils/datos.py`, así que se pueden agregar o editar
casos sin tocar el código de los tests:
- `datos/login.csv`: una fila por caso de login (`usuario,clave,debe_funcionar,descripcion`).
- `datos/productos.json`: lista de productos con `nombre` y `precio`.

## Instalación de dependencias
Requisitos previos: **Python 3**, **Google Chrome** y **Git**.

```bash
pip install -r requirements.txt
```
> Opcional (recomendado): crear antes un entorno virtual con `python -m venv .venv` y activarlo
> (Mac/Linux: `source .venv/bin/activate`, Windows: `.venv\Scripts\activate`).

## Configuración de la API key (tests de API)
Los tests de API usan [ReqRes](https://reqres.in), que pide una clave gratuita:

1. Registrate en https://app.reqres.in/ y copiá tu *key*
2. Copiá el archivo modelo: `cp .env.example .env`
3. Abrí `.env` y completá: `REQRES_API_KEY=tu_clave`

El archivo `.env` está ignorado por Git: la clave no se sube al repositorio.
Si falta la clave, los tests de API se omiten (`SKIPPED`) con un mensaje que lo indica.

## Ejecución de las pruebas
Con el entorno virtual activado:
```bash
pytest -v                      # todos los tests
pytest -m smoke -v             # solo los tests críticos (smoke)
pytest -m login -v             # solo los tests de login
pytest tests/test_carrito.py -v   # un archivo en particular
pytest tests/test_login_csv.py -v     # login con datos del CSV
pytest tests/test_carrito_json.py -v  # carrito con datos del JSON
pytest -m api -v                  # solo los tests de API
pytest tests/ tests_api/ -v       # UI + API
pytest -m e2e -v                  # solo el flujo completo POST -> PATCH -> DELETE
```

Marcadores disponibles: `smoke`, `login`, `catalogo`, `carrito`, `api`, `e2e`
(se listan con `pytest --markers`).

## Reportes y logs
Después de cada corrida se generan:
- `reports/reporte.html`: reporte en un único archivo HTML.
- `reports/capturas/`: capturas de pantalla (`.png`) de los tests de UI que fallan, con el nombre del test y la fecha y hora.
- `logs/ejecucion.log`: log de toda la corrida, con la hora y el nivel (INFO, ERROR) de cada paso.

## Cómo interpretar los reportes
Abrí `reports/reporte.html` en el navegador:
- Arriba están el título y el bloque *Environment* (autor, proyecto y versiones).
- La tabla lista cada test con su resultado (`Passed`, `Failed`, `Rerun`, `Skipped`) y su duración.
- Al hacer clic en una fila se expande. En los tests de UI que fallan se ve la captura de pantalla del momento del error, y en todos se ve el log de esa prueba.
- Un test que falla se reintenta una vez: el primer intento aparece como `Rerun` y el segundo, con el resultado final. Si falla de nuevo, queda como `Failed`.
- Los tests de API figuran como `Skipped` si falta la clave en `.env`.