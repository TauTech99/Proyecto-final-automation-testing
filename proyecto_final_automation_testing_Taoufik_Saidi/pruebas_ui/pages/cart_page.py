from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class CartPage:

    _TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    _CART_ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    _ITEM_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    _REMOVE_BACKPACK = (By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']")
    _CONTINUE_SHOPPING = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    _CHECKOUT_BTN = (By.CSS_SELECTOR, "[data-test='checkout']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self):
        title = self.wait.until(
            EC.presence_of_element_located(self._TITLE)
        )
        return title.text

    def get_item_names(self):
        items = self.wait.until(
            EC.presence_of_all_elements_located(self._ITEM_NAME)
        )
        return [item.text for item in items]

    def get_item_count(self):
        items = self.driver.find_elements(*self._CART_ITEMS)
        return len(items)

    def wait_until_empty(self):
        self.wait.until(
            lambda d: len(d.find_elements(*self._CART_ITEMS)) == 0
        )

    def remove_backpack(self):
        self.wait.until(
            EC.element_to_be_clickable(self._REMOVE_BACKPACK)
        ).click()

    def continue_shopping(self):
        self.wait.until(
            EC.element_to_be_clickable(self._CONTINUE_SHOPPING)
        ).click()

    def checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self._CHECKOUT_BTN)
        ).click()
