from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config import settings
from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")

    def login(self, username=settings.VALID_USERNAME, password=settings.VALID_PASSWORD):
        self.driver.get(settings.LOGIN_URL)
        self.set_text(self.USERNAME, username)
        self.set_text(self.PASSWORD, password)
        self.click(self.SUBMIT)
        self.wait.until(EC.url_contains("/dashboard"))
