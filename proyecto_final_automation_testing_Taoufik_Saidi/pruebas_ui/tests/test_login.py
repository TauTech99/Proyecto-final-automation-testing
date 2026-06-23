import pytest
from faker import Faker
from pages.login_page import LoginPage
from utils.helper import load_user_csv


csv_users = load_user_csv("data/users.csv")
fake = Faker()


@pytest.mark.smoke
@pytest.mark.parametrize("username,password,expected", csv_users)
def test_login_con_datos_csv(driver, username, password, expected):
    """Login data-driven: usa los usuarios leidos del CSV externo."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    if expected == "success":
        assert "/inventory.html" in driver.current_url
    else:
        error = login_page.get_error_message()
        assert "locked out" in error.lower()


@pytest.mark.smoke
def test_login_exitoso(driver):
    """Verifica que standard_user puede loguearse correctamente."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "/inventory.html" in driver.current_url


@pytest.mark.negativo
def test_login_usuario_bloqueado(driver):
    """Verifica que locked_out_user recibe mensaje de error."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    error = login_page.get_error_message()
    assert "locked out" in error.lower()


@pytest.mark.negativo
def test_login_password_incorrecto(driver):
    """Verifica que un password incorrecto muestra error."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "contraseña_falsa")

    error = login_page.get_error_message()
    assert "do not match" in error.lower()


@pytest.mark.negativo
@pytest.mark.parametrize("i", range(3))
def test_login_usuario_random_invalido(driver, i):
    """Verifica que usuarios generados aleatoriamente no pueden loguearse."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(fake.user_name(), fake.password())

    error = login_page.get_error_message()
    assert "do not match" in error.lower()
