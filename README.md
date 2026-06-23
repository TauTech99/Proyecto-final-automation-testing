# Framework de Automatización de Pruebas

Proyecto final integrador del curso QA Automation — TalentoTech. Framework completo de testing automatizado que incluye pruebas de UI (Selenium WebDriver), pruebas de API (Requests) y pruebas BDD (Behave), aplicando el patrón Page Object Model.

## Tecnologías Utilizadas

- **Python 3.12** — Lenguaje principal
- **Pytest** — Framework de testing
- **Behave** — Framework BDD (Behavior-Driven Development)
- **Selenium WebDriver** — Automatización de interfaces web
- **Requests** — Pruebas de API REST
- **Webdriver Manager** — Gestión automática de ChromeDriver
- **Faker** — Generación de datos aleatorios
- **pytest-html** — Reportes HTML detallados
- **Git / GitHub** — Control de versiones

## Estructura del Proyecto

```
proyecto_final_automation_testing/
│
├── pruebas_ui/                    # Pruebas de interfaz web
│   ├── conftest.py                # Fixtures, screenshots, logging
│   ├── pytest.ini                 # Configuración y markers
│   ├── requirements.txt           # Dependencias UI
│   ├── data/
│   │   └── users.csv             # Datos de prueba externalizados
│   ├── pages/
│   │   ├── login_page.py         # Page Object: login
│   │   ├── inventory_page.py     # Page Object: productos
│   │   ├── cart_page.py          # Page Object: carrito
│   │   └── checkout_page.py      # Page Object: checkout
│   ├── tests/
│   │   ├── test_login.py         # Tests de login
│   │   ├── test_inventory.py     # Tests de inventario
│   │   ├── test_cart.py          # Tests del carrito
│   │   └── test_checkout.py      # Tests de checkout
│   ├── utils/
│   │   └── helper.py             # Driver, carga de datos, logging
│   ├── logs/                      # Logs de ejecución
│   ├── screenshots/               # Capturas en caso de fallo
│   └── reports/                   # Reportes HTML generados
│
├── pruebas_api/                   # Pruebas de API REST
│   ├── conftest.py                # Fixtures de datos
│   ├── pytest.ini                 # Configuración y markers (pytest)
│   ├── behave.ini                 # Configuración (behave)
│   ├── requirements.txt           # Dependencias API + BDD
│   ├── pages/
│   │   ├── posts_api.py          # Métodos para /posts
│   │   └── users_api.py          # Métodos para /users
│   ├── tests/
│   │   ├── test_posts.py         # Tests pytest de posts
│   │   └── test_users.py         # Tests pytest de users
│   ├── features/                  # Tests BDD con Behave
│   │   ├── environment.py        # Configuración del entorno BDD
│   │   ├── posts.feature         # Escenarios BDD de posts
│   │   ├── users.feature         # Escenarios BDD de users
│   │   └── steps/
│   │       ├── api_posts_steps.py # Step definitions de posts
│   │       └── api_users_steps.py # Step definitions de users
│   ├── utils/
│   │   └── logger.py             # Sistema de logging
│   ├── logs/                      # Logs de ejecución
│   └── reports/                   # Reportes HTML generados
│
└── README.md                      # Este archivo
```

## Cómo Instalar las Dependencias

```bash
# Crear y activar entorno virtual
python -m venv .venv
source .venv/bin/activate

# Instalar todas las dependencias
pip install -r pruebas_api/requirements.txt
pip install -r pruebas_ui/requirements.txt
```

## Cómo Ejecutar las Pruebas

### Pruebas UI (Selenium)
```bash
cd pruebas_ui
python -m pytest -v
```

### Pruebas API (Requests + Pytest)
```bash
cd pruebas_api
python -m pytest -v
```

### Pruebas API (BDD con Behave)
```bash
cd pruebas_api
python -m behave
```

### Ejecutar por markers
```bash
# Pytest
python -m pytest -m smoke -v        # Solo tests críticos
python -m pytest -m negativo -v     # Solo escenarios negativos

# Behave
python -m behave --tags=smoke       # Solo escenarios @smoke
python -m behave --tags=negativo    # Solo escenarios @negativo
```

---

## Pruebas de UI — SauceDemo (18 tests)

Sitio web testeado: [https://www.saucedemo.com/](https://www.saucedemo.com/)

### Flujos cubiertos

| Módulo | Test | Tipo | Descripción |
|--------|------|------|-------------|
| Login | test_login_con_datos_csv[3 casos] | Smoke | Login data-driven con usuarios leídos del CSV externo |
| Login | test_login_exitoso | Smoke | Login con credenciales válidas |
| Login | test_login_usuario_bloqueado | Negativo | Usuario bloqueado recibe error |
| Login | test_login_password_incorrecto | Negativo | Password incorrecto muestra error |
| Login | test_login_usuario_random_invalido[0-2] | Negativo | Usuarios aleatorios (Faker) rechazados |
| Inventario | test_inventory_muestra_titulo | Smoke | Verifica título "Products" |
| Inventario | test_agregar_producto_al_carrito | Smoke | Badge del carrito muestra "1" |
| Inventario | test_ir_al_carrito | Smoke | Navega correctamente a cart.html |
| Carrito | test_producto_aparece_en_carrito | Smoke | Producto agregado visible en carrito |
| Carrito | test_remover_producto_del_carrito | Smoke | Carrito vacío después de remover |
| Carrito | test_continue_shopping_vuelve_al_inventario | Smoke | Botón regresa al inventario |
| Checkout | test_checkout_completo | Smoke | Flujo completo con datos dinámicos (Faker) |
| Checkout | test_checkout_sin_datos | Negativo | Error sin completar formulario |
| Checkout | test_checkout_sin_postal_code | Negativo | Error sin código postal |

### Características técnicas
- **Page Object Model**: 4 clases (LoginPage, InventoryPage, CartPage, CheckoutPage)
- **Esperas explícitas**: WebDriverWait + Expected Conditions en todas las interacciones
- **Screenshots automáticos**: Se capturan con fecha/hora cuando un test falla y se embeben en el reporte HTML
- **Datos parametrizados**: CSV externo (login data-driven) + Faker para datos dinámicos
- **Chrome optimizado**: Password Manager deshabilitado para evitar popups

---

## Pruebas de API — JSONPlaceholder (9 tests pytest + 9 escenarios BDD)

API testeada: [https://jsonplaceholder.typicode.com/](https://jsonplaceholder.typicode.com/)

### Tests Pytest — Endpoints cubiertos

| Test | Método | Endpoint | Descripción |
|------|--------|----------|-------------|
| test_get_all_posts | GET | /posts | Obtener todos los posts, validar lista |
| test_get_post_by_id | GET | /posts/1 | Obtener post, validar estructura JSON |
| test_get_post_inexistente | GET | /posts/99999 | Validar respuesta 404 (negativo) |
| test_create_post | POST | /posts | Crear post, validar status 201 |
| test_delete_post | DELETE | /posts/1 | Eliminar post, validar status 200 |
| test_get_all_users | GET | /users | Obtener 10 usuarios |
| test_get_user_by_id | GET | /users/1 | Validar estructura completa del usuario |
| test_create_user | POST | /users | Crear usuario, validar respuesta |
| test_encadenamiento_crear_y_obtener | POST+GET | /users | Crear recurso y luego obtenerlo |

### Tests BDD (Behave) — Escenarios cubiertos

Los mismos endpoints de API están cubiertos con **Behave** usando sintaxis Gherkin en español. Los archivos `.feature` sirven como documentación viva del sistema.

| Feature | Escenario | Tag | Descripción |
|---------|-----------|-----|-------------|
| Posts | Obtener todos los posts | @smoke | GET /posts → 200, lista con elementos |
| Posts | Obtener un post por ID | @smoke | GET /posts/1 → 200, estructura válida |
| Posts | Obtener un post inexistente | @negativo | GET /posts/99999 → 404 |
| Posts | Crear un nuevo post | @smoke | POST /posts → 201, datos correctos |
| Posts | Eliminar un post | @smoke | DELETE /posts/1 → 200 |
| Users | Obtener todos los usuarios | @smoke | GET /users → 200, 10 usuarios |
| Users | Obtener un usuario por ID | @smoke | GET /users/1 → 200, estructura válida |
| Users | Crear un nuevo usuario | @smoke | POST /users → 201, datos correctos |
| Users | Encadenamiento crear y obtener | @smoke | POST → GET secuencial |

### Validaciones implementadas
- **Códigos de estado**: 200, 201, 404
- **Estructura JSON**: Verificación de keys (id, title, body, userId, name, email)
- **Contenido**: Datos enviados coinciden con los devueltos
- **Tipos de dato**: Respuesta es lista, longitud correcta
- **Encadenamiento**: POST → GET para validar flujo completo

---

## Cómo Interpretar los Reportes

### Reporte HTML (Pytest)
Después de ejecutar los tests se genera `reports/report.html` en cada carpeta. Abrirlo en el navegador para ver:
- Resumen general (cantidad de tests pasados/fallados)
- Duración de cada test individual
- Detalle completo de errores en tests fallados

### Reporte BDD (Behave)
La salida de `python -m behave` muestra cada escenario paso a paso en español con el resultado de cada step (passed/failed/skipped).

### Screenshots (solo UI)
Si un test de UI falla, se guarda automáticamente una captura en `screenshots/` con formato:
```
YYYY-MM-DD_HH-MM-SS_nombre_del_test.png
```

### Logs
El archivo `logs/execution.log` en cada carpeta registra:
- Timestamp de cada acción
- Resultado de cada test (PASSED/FAILED)
- En API: cada petición HTTP con su status code

---

## Resumen de Cobertura

| Área | Framework | Tests | Métodos HTTP | Escenarios |
|------|-----------|-------|--------------|------------|
| UI | Pytest | 18 | — | Login, Inventario, Carrito, Checkout |
| API | Pytest | 9 | GET, POST, DELETE | Posts, Users, Encadenamiento |
| API | Behave (BDD) | 9 | GET, POST, DELETE | Posts, Users, Encadenamiento |
| **Total** | — | **36** | **3 métodos** | **Positivos + Negativos** |
