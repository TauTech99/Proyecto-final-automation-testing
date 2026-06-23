from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class LoginPage:

    URL = "https://www.saucedemo.com/"

    _USERNAME = (By.ID, "user-name")
    _PASSWORD = (By.ID , "password")
    _LOGIN_BTN = (By.ID , "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR,"[data-test='error']")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver , 10)

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.wait.until(
            EC.presence_of_element_located(self._USERNAME)
        ).send_keys(username)

        self.wait.until(
            EC.presence_of_element_located(self._PASSWORD)
        ).send_keys(password)

        self.wait.until(
            EC.element_to_be_clickable(self._LOGIN_BTN)
        ).click()

    def get_error_message(self):
        error = self.wait.until(
            EC.presence_of_element_located(self._ERROR_MESSAGE)
        )
        return error.text
