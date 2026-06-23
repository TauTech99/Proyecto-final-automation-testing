import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
def test_producto_aparece_en_carrito(driver):
    """Verifica que la mochila aparece en el carrito despues de agregarla."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    items = cart.get_item_names()
    assert "Sauce Labs Backpack" in items


@pytest.mark.smoke
def test_remover_producto_del_carrito(driver):
    """Verifica que al remover un producto, el carrito queda vacio."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.remove_backpack()
    cart.wait_until_empty()

    assert cart.get_item_count() == 0


@pytest.mark.smoke
def test_continue_shopping_vuelve_al_inventario(driver):
    """Verifica que 'Continue Shopping' vuelve a la pagina de productos."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.continue_shopping()

    assert "/inventory.html" in driver.current_url
