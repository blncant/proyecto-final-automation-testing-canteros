# Framework de automatización de pruebas: UI (SauceDemo) y API (ReqRes y JSONPlaceholder)

## Propósito del proyecto
Framework de pruebas automatizadas en Python que combina dos tipos de pruebas:

- **UI**, con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com). Aplica el patrón
  **Page Object Model (POM)**: cada página del sitio tiene su propia clase en `pages/`.
- **API**, con la biblioteca Requests sobre [ReqRes](https://reqres.in) y
  [JSONPlaceholder](https://jsonplaceholder.typicode.com).

Los tests son independientes entre sí: una fixture le entrega a cada test de UI un navegador
nuevo y lo cierra al terminar, así que la falla de uno no afecta a los demás.

## Tecnologías utilizadas
- **Python 3**
- **Pytest**
- **Selenium WebDriver**
- **Requests** (pruebas de API)
- **pytest-html** (reporte HTML)
- **pytest-rerunfailures** (reintento automático de tests que fallan)
- **python-dotenv** (carga de la clave de API desde el archivo `.env`)
- **Faker** (datos de prueba aleatorios)
- **Git y GitHub**

## Estructura del proyecto
```
├── datos/                  # Datos de prueba externos
│   ├── login.csv           # Casos de login (usuario, clave, resultado esperado)
│   └── productos.json      # Productos del catálogo (nombre y precio)
├── pages/                  # Page Objects (un archivo por página)
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/                  # Tests de UI, escritos con los Page Objects
│   ├── test_login.py
│   ├── test_login_csv.py       # Login parametrizado con datos/login.csv
│   ├── test_catalogo.py
│   ├── test_carrito.py
│   └── test_carrito_json.py    # Carrito parametrizado con datos/productos.json
├── tests_api/              # Tests de API (ReqRes y JSONPlaceholder)
│   ├── conftest.py         # Fixture api_reqres (sesión con la clave)
│   ├── test_login_api.py
│   ├── test_users_api.py
│   ├── test_post_lifecycle.py  # Ciclo POST -> PATCH -> DELETE (JSONPlaceholder)
│   └── test_create_user_api.py
├── utils/
│   ├── helpers.py          # Constantes, esperas y capturas de pantalla
│   ├── api_config.py       # URL base, timeout y lectura de la clave
│   └── datos.py            # Lectura de los archivos CSV y JSON
├── reports/                # Reporte HTML y capturas (se generan al correr)
├── logs/                   # Log de ejecución (se genera al correr)
├── conftest.py             # Fixtures (driver, credenciales_validas, usuario_logueado)
│                           # y hooks del reporte (metadatos y captura al fallar)
├── pytest.ini              # Configuración de pytest, reporte, log y marcadores
├── .env.example            # Plantilla para la clave de API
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
git clone <URL-del-repositorio>
cd <carpeta-del-proyecto>
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Configuración de la API key (pruebas de API con ReqRes)
ReqRes requiere una API key gratuita. Para correr los tests de `tests_api/`:

1. Creá una cuenta gratis en https://reqres.in y generá tu key.
2. Copiá `.env.example` como `.env`.
3. Pegá tu key en el `.env`, en la variable `REQRES_API_KEY`.

Si no hay key, los tests que dependen de ReqRes se omiten (skip) y el resto corre normal.
El archivo `.env` está en `.gitignore`: nunca se sube al repositorio.

## Ejecución de las pruebas
Con el entorno virtual activado:
```bash
pytest -v                         # todos los tests (UI + API)
pytest -m smoke -v                # solo los tests críticos (smoke)
pytest -m login -v                # solo los tests de login
pytest tests/ -v                  # solo UI
pytest tests_api/ -v              # solo API
pytest tests/test_carrito.py -v   # un archivo en particular
pytest tests/test_login_csv.py -v     # login con datos del CSV
pytest tests/test_carrito_json.py -v  # carrito con datos del JSON
pytest -m api -v                  # solo los tests de API
pytest -m e2e -v                  # solo el flujo completo POST -> PATCH -> DELETE
```


## Cómo interpretar los reportes

- **`reports/reporte.html`**: reporte en un único archivo HTML, para abrir con el navegador.
  Muestra el resumen (cuántos tests pasaron, fallaron o se reintentaron) y la lista de todos los
  tests con su estado, su duración y los metadatos de la corrida (autor y proyecto). Los estados son:
  - **Passed**: el test pasó.
  - **Failed**: el test falló. Al expandir la fila se ve el detalle del error y la
    **captura de pantalla** del navegador en el momento de la falla (en los tests de UI).
  - **Rerun**: el test falló, se reintentó automáticamente una vez y se muestra el intento fallido.
- **`reports/capturas/`**: las mismas capturas como archivos PNG, con el nombre del test y la
  fecha y hora (`nombre_AAAAMMDD_HHMMSS.png`).
- **`logs/ejecucion.log`**: registro de toda la corrida. Cada línea trae fecha y hora, nivel
  (INFO, ERROR), módulo que la escribió y mensaje. Sirve para reconstruir qué hizo cada test.
  Las fallas aparecen como `Test fallido: <nombre del test>` con el motivo del error debajo.

Los archivos de `reports/` y `logs/` se regeneran en cada corrida y no se suben a Git.