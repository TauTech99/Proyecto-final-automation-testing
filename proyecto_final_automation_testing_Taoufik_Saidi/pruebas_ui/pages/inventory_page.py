from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class InventoryPage:

    _TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    _ADD_BACKPACK = (By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']")
    _CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    _CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self):
        title = self.wait.until(
            EC.presence_of_element_located(self._TITLE)
        )
        return title.text

    def add_backpack_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self._ADD_BACKPACK)
        ).click()

    def get_cart_count(self):
        badge = self.wait.until(
            EC.presence_of_element_located(self._CART_BADGE)
        )
        return badge.text

    def go_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self._CART_LINK)
        ).click()
