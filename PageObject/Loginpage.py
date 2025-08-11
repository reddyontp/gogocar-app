import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Loginpage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    username = (By.CSS_SELECTOR, "#username")
    password = (By.CSS_SELECTOR, "#password")
    login = (By.XPATH, "//button[contains(@class, 'login-button')]")  # ✅ fixed locator

    def usernameinput(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(Loginpage.username)
        ).send_keys("8106522578")

    def passwordinput(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(Loginpage.password)
        ).send_keys("123456789")

    def click_on_login(self):
        login_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(Loginpage.login)
        )

        login_button.click()
        time.sleep(4)
