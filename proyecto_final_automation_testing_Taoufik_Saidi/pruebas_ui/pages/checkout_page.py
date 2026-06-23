from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class CheckoutPage:

    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")
    _FINISH_BTN = (By.ID, "finish")
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_form(self, first_name, last_name, postal_code):
        field = self.wait.until(
            EC.visibility_of_element_located(self._FIRST_NAME)
        )
        field.clear()
        field.send_keys(first_name)

        last = self.driver.find_element(*self._LAST_NAME)
        last.clear()
        last.send_keys(last_name)

        postal = self.driver.find_element(*self._POSTAL_CODE)
        postal.clear()
        postal.send_keys(postal_code)

    def click_continue(self):
        btn = self.wait.until(
            EC.element_to_be_clickable(self._CONTINUE_BTN)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        self.driver.execute_script("arguments[0].click();", btn)

    def wait_for_overview(self):
        self.wait.until(
            EC.visibility_of_element_located(self._FINISH_BTN)
        )

    def click_finish(self):
        btn = self.wait.until(
            EC.element_to_be_clickable(self._FINISH_BTN)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        self.driver.execute_script("arguments[0].click();", btn)

    def get_complete_message(self):
        header = self.wait.until(
            EC.visibility_of_element_located(self._COMPLETE_HEADER)
        )
        return header.text

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(self._ERROR_MESSAGE)
        )
        return error.text
