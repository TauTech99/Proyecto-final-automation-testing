import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_inventory_muestra_titulo(driver):
    """Verifica que despues del login se muestra el titulo 'Products'."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"


@pytest.mark.smoke
def test_agregar_producto_al_carrito(driver):
    """Verifica que al agregar la mochila, el badge del carrito muestra '1'."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()

    assert inventory.get_cart_count() == "1"


@pytest.mark.smoke
def test_ir_al_carrito(driver):
    """Verifica que al hacer click en el carrito, navega a cart.html."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.go_to_cart()

    assert "/cart.html" in driver.current_url
