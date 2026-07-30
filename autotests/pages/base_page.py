from selenium.common import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait as WdW
from selenium.webdriver.support import expected_conditions as ec


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WdW(driver, 10)

    def find_element(self, locator):
        try:
            return self.wait.until(ec.visibility_of_element_located(locator))
        except TimeoutException:
            return None

    def click(self, locator):
        self.find_element(locator).click()

    def fill_input(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
