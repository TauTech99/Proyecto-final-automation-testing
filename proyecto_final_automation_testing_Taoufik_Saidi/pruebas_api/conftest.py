import pytest
from pathlib import Path


# ── Directorios necesarios ────────────────────────────────────────────────────
Path("reports").mkdir(exist_ok=True)
Path("logs").mkdir(exist_ok=True)


# ── Fixtures de datos para los tests ─────────────────────────────────────────
@pytest.fixture
def post_data():
    """Datos de prueba para crear un post."""
    return {
        "title": "Post de prueba automatizado",
        "body": "Contenido generado por el framework de testing",
        "userId": 1
    }


@pytest.fixture
def user_data():
    """Datos de prueba para crear un usuario."""
    return {
        "name": "Test Automation User",
        "username": "automation_tester",
        "email": "automation@testing.com"
    }


# ── Titulo personalizado del reporte HTML ─────────────────────────────────────
def pytest_html_report_title(report):
    report.title = "Pruebas API — JSONPlaceholder"
