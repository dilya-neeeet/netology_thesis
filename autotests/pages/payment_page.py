from selenium.webdriver.common.by import By
from .base_page import BasePage


class PaymentPage(BasePage):
    CARD_NUM = (By.CSS_SELECTOR, "input[placeholder='0000 0000 0000 0000']")
    MONTH = (By.CSS_SELECTOR, "input[placeholder='08']")
    YEAR = (By.CSS_SELECTOR, "input[placeholder='22']")
    OWNER = (By.XPATH, "(//input)[4]")
    CVC = (By.CSS_SELECTOR, "input[placeholder='999']")
    SUBMIT = (By.XPATH, "//span[text()='Продолжить']/..")

    APPROVED_MESSAGE = (By.XPATH, "//*[text()='Успешно']")
    DECLINED_MESSAGE = (By.XPATH, "//*[text()='Ошибка']")

    CARD_NUMBER_ERROR = (By.CSS_SELECTOR, "[data-test-id='card-number'] .input__sub")
    MONTH_ERROR = (By.XPATH, "//span[text()='Месяц']/../following-sibling::span[@class='input__sub']")
    YEAR_ERROR = (By.CSS_SELECTOR, "[data-test-id='year'] .input__sub")
    OWNER_ERROR = (By.CSS_SELECTOR, "[data-test-id='owner'] .input__sub")
    CVC_ERROR = (By.CSS_SELECTOR, "[data-test-id='cvc'] .input__sub")

    def get_all_visible_errors(self) -> list:
        """Возвращает список текстов всех видимых сообщений об ошибках"""
        errors = self.driver.find_elements(By.CSS_SELECTOR, ".input__sub")
        return [el.text for el in errors if el.is_displayed()]

    def get_card_num_error(self):
        return self.find_element(self.CARD_NUMBER_ERROR).text

    def get_month_error(self):
        return self.find_element(self.MONTH_ERROR).text

    def get_year_error(self):
        return self.find_element(self.YEAR_ERROR).text

    def get_owner_error(self):
        return self.find_element(self.OWNER_ERROR).text

    def get_cvc_error(self):
        return self.find_element(self.CVC_ERROR).text


    def fill_form(self, card_num, month, year, owner, cvc):
        self.fill_input(self.CARD_NUM, card_num)
        self.fill_input(self.MONTH, month)
        self.fill_input(self.YEAR, year)
        self.fill_input(self.OWNER, owner)
        self.fill_input(self.CVC, cvc)

    def submit(self):
        self.click(self.SUBMIT)

    def get_success_message(self):
        try:
            element = self.find_element(self.APPROVED_MESSAGE)
            return element.text
        except:
            # Если элемента нет — возвращаем пустую строку или None
            return None

    def get_error_message(self):
        """Возвращает текст сообщения об ошибке, если оно есть"""
        try:
            element = self.find_element(self.DECLINED_MESSAGE)
            return element.text
        except:
            # Если элемента нет — возвращаем пустую строку или None
            return None

    def is_error_message_displayed(self):
        """Проверяет, есть ли сообщение об ошибке на странице"""
        try:
            return self.driver.find_element(*self.DECLINED_MESSAGE).is_displayed()
        except:
            return False

    def is_success_message_displayed(self):
        """Проверяет, есть ли сообщение об успехе на странице"""
        try:
            return self.driver.find_element(*self.APPROVED_MESSAGE).is_displayed()
        except:
            return False