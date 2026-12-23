from selenium.webdriver.support import expected_conditions as EC
from selenium.common import exceptions
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from Utilities.logger import get_logger

class BasePage:
    def __init__(self,driver,timeout=10):
        self.driver=driver
        self.timeout=timeout
        self.logger = get_logger(self.__class__.__name__)

        self.logger.info("BasePage initialized")

    def _wait(self):
        return WebDriverWait(self.driver,self.timeout)


    def enter_text(self, locator, text):
        try:
            element = self._wait().until(
                EC.visibility_of_element_located(locator)
            )
            element.clear()
            element.send_keys(text)
            self.logger.info(f"Entered text into: {locator}")

        except Exception:
            self.logger.exception(f"Failed to enter text: {locator}")
            raise


    def click_element(self, locator):
        try:
            element = self._wait().until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Clicked element: {locator}")

        except Exception:
            self.logger.exception(f"Failed to click element: {locator}")
            raise

    def is_visible(self, locator):
        self.logger.info(f"checking for the visble of element{locator}")
        element = self._wait().until(
            EC.visibility_of_element_located(locator)
        )
        return element.is_displayed()

    def get_text(self, locator):
        self.logger.info(f"Extracting the text of the element{locator}")
        element = self._wait().until(
            EC.visibility_of_element_located(locator)
        )
        return element.text.strip()

