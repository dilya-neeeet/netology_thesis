from selenium.webdriver.common.by import By
from .base_page import BasePage


class MainPage(BasePage):
    BUY_BUTTON = (By.XPATH, "//span[text()='Купить']/..")
    CREDIT_BUTTON = (By.XPATH, "//span[text()='Купить в кредит']/..")

    def open(self):
        self.driver.get("http://localhost:8080")

    def click_buy(self):
        self.click(self.BUY_BUTTON)

    def click_credit(self):
        self.click(self.CREDIT_BUTTON)
