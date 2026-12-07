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
├── utils/
│   ├── helpers.py          # Constantes, esperas y capturas
│   └── datos.py            # Lectura de los archivos CSV y JSON
├── reports/                # Reporte HTML y log de ejecución (se generan al correr)
├── conftest.py             # Fixtures: driver, credenciales_validas, usuario_logueado
├── pytest.ini              # Configuración de pytest y marcadores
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

## Ejecución de las pruebas
Con el entorno virtual activado:
```bash
pytest -v                      # todos los tests
pytest -m smoke -v             # solo los tests críticos (smoke)
pytest -m login -v             # solo los tests de login
pytest tests/test_carrito.py -v   # un archivo en particular
pytest tests/test_login_csv.py -v     # login con datos del CSV
pytest tests/test_carrito_json.py -v  # carrito con datos del JSON
```

Marcadores disponibles: `smoke`, `login`, `catalogo`, `carrito`
(se listan con `pytest --markers`).

## Evidencias generadas
- `reports/reporte.html`: reporte con el resultado de cada test
- `reports/ejecucion.log`: log de la ejecución