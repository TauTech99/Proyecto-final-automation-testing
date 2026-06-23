import base64
import pytest
from datetime import datetime
from pathlib import Path
from utils.helper import get_driver, logger


# ── Directorios necesarios ────────────────────────────────────────────────────
Path("screenshots").mkdir(exist_ok=True)
Path("reports").mkdir(exist_ok=True)


# ── Fixture principal del driver ──────────────────────────────────────────────
@pytest.fixture
def driver():
    """Inicializa el navegador Chrome y lo cierra al terminar el test."""
    driver = get_driver()
    yield driver
    driver.quit()


# ── Hook: captura screenshot con fecha/hora cuando un test falla ──────────────
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        if report.passed:
            logger.info(f"PASSED: {item.name}")
        elif report.failed:
            logger.error(f"FAILED: {item.name}")
            driver = item.funcargs.get("driver")

            if driver:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                test_name = item.name
                filename = f"screenshots/{timestamp}_{test_name}.png"
                driver.save_screenshot(filename)
                logger.error(f"Screenshot guardado: {filename}")

                # Embebe la captura en el reporte HTML (pytest-html)
                pytest_html = item.config.pluginmanager.getplugin("html")
                if pytest_html:
                    with open(filename, "rb") as image_file:
                        encoded = base64.b64encode(image_file.read()).decode("utf-8")
                    extras = getattr(report, "extras", [])
                    extras.append(pytest_html.extras.image(encoded, mime_type="image/png"))
                    report.extras = extras


# ── Titulo personalizado del reporte HTML ─────────────────────────────────────
def pytest_html_report_title(report):
    report.title = "Pruebas UI — SauceDemo"
