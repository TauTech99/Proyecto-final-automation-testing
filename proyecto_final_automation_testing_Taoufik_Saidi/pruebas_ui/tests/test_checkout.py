import pytest
from faker import Faker
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


fake = Faker()


@pytest.mark.smoke
def test_checkout_completo(driver):
    """Flujo completo: login -> agregar producto -> carrito -> checkout -> finish."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_form(fake.first_name(), fake.last_name(), fake.postcode())
    checkout.click_continue()
    checkout.wait_for_overview()
    checkout.click_finish()

    message = checkout.get_complete_message()
    assert "thank you" in message.lower()


@pytest.mark.negativo
def test_checkout_sin_datos(driver):
    """Verifica que sin completar el formulario muestra error."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.click_continue()

    error = checkout.get_error_message()
    assert "first name" in error.lower()


@pytest.mark.negativo
def test_checkout_sin_postal_code(driver):
    """Verifica que sin codigo postal muestra error."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack_to_cart()
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_form("Juan", "Perez", "")
    checkout.click_continue()

    error = checkout.get_error_message()
    assert "postal code" in error.lower()
