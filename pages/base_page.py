import sys

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings

SELECT_ALL = Keys.COMMAND if sys.platform == "darwin" else Keys.CONTROL


def retry_on_stale(action, attempts=4):

    for attempt in range(attempts):
        try:
            return action()
        except StaleElementReferenceException:
            if attempt == attempts - 1:
                raise


class BasePage:


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, settings.TIMEOUT, ignored_exceptions=(StaleElementReferenceException,)
        )

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        retry_on_stale(lambda: self.clickable(locator).click())

    def set_text(self, locator, text):

        def action():
            element = self.visible(locator)
            element.send_keys(SELECT_ALL, "a")
            element.send_keys(Keys.BACKSPACE)
            if text:
                element.send_keys(text)

        retry_on_stale(action)

    def value_of(self, locator):
        return retry_on_stale(lambda: self.visible(locator).get_attribute("value"))

    def text_of(self, locator):
        return retry_on_stale(lambda: self.visible(locator).text.strip())
