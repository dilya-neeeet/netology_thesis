import time
import allure
from pages.main_page import MainPage
from pages.payment_page import PaymentPage
from data.test_data import APPROVED_CARD, DECLINED_CARD, INVALID_CARD_NUM, INVALID_YEAR, INVALID_MONTH, EXPIRED_CARD


def check_db_status(cursor, expected_status, table="credit_request_entity", max_attempts=10):
    """
    Проверяет статус последней записи в БД с повторными попытками.
    Возвращает True, если статус совпадает с ожидаемым.
    """
    for attempt in range(max_attempts):
        cursor.execute(
            f"SELECT status FROM {table} ORDER BY created DESC LIMIT 1"
        )
        result = cursor.fetchone()
        if result is not None and result[0] == expected_status:
            return True
        time.sleep(1)
    return False


@allure.feature('Оплата в кредит')
class TestCredit:

    @allure.title('Успешная оплата в кредит')
    def test_successful_credit(self, driver, db_connection):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Ожидание появления формы оплаты'):
            time.sleep(2)

        with allure.step('Заполнение формы оплаты'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                APPROVED_CARD['number'],
                APPROVED_CARD['month'],
                APPROVED_CARD['year'],
                APPROVED_CARD['owner'],
                APPROVED_CARD['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка статуса в БД'):
            with db_connection.cursor() as cursor:
                assert check_db_status(cursor, "APPROVED", "credit_request_entity"), "Статус APPROVED не найден в БД"

        with allure.step('Проверка сообщения об успехе'):
            success_message = payment_page.get_success_message()
            assert "Успешно" in success_message, f"Ожидалось 'Успешно', получено '{success_message}'"

    @allure.title('Оплата в кредит отклонена')
    def test_declined_credit(self, driver, db_connection):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Ожидание появления формы оплаты'):
            time.sleep(2)

        with allure.step('Заполнение формы оплаты'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                DECLINED_CARD['number'],
                DECLINED_CARD['month'],
                DECLINED_CARD['year'],
                DECLINED_CARD['owner'],
                DECLINED_CARD['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка статуса в БД'):
            with db_connection.cursor() as cursor:
                assert check_db_status(cursor, "DECLINED", "credit_request_entity"), "Статус DECLINED не найден в БД"

        with allure.step('Проверка сообщения об ошибке'):
            if payment_page.is_success_message_displayed() and payment_page.is_error_message_displayed():
                assert False, 'Выведено два сообщения: об успехе и об ошибке'

            elif payment_page.is_success_message_displayed():
                assert False, "Ожидалось сообщение об ошибке, но появилось сообщение об успехе"

            assert payment_page.is_error_message_displayed(), "Сообщение об ошибке не появилось!"

    @allure.title('Неверный формат номера карты (кредит)')
    def test_invalid_card_num_credit(self, driver, db_connection):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнение формы оплаты невалидными данными'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                INVALID_CARD_NUM['number'],
                INVALID_CARD_NUM['month'],
                INVALID_CARD_NUM['year'],
                INVALID_CARD_NUM['owner'],
                INVALID_CARD_NUM['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке'):
            max_attempts = 10
            for attempt in range(max_attempts):
                success = payment_page.is_success_message_displayed()
                error = payment_page.is_error_message_displayed()

                if success or error:
                    break
                time.sleep(1)
            else:
                assert False, "Не появилось НИКАКОГО сообщения за 10 секунд!"

            if payment_page.is_success_message_displayed() and payment_page.is_error_message_displayed():
                assert False, 'Выведено два сообщения: об успехе и об ошибке'

            elif payment_page.is_success_message_displayed():
                assert False, "Ожидалось сообщение об ошибке, но появилось сообщение об успехе"

            assert payment_page.is_error_message_displayed(), "Сообщение об ошибке не появилось!"

    @allure.title('Неверный формат месяца (кредит)')
    def test_invalid_month_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнение формы оплаты с невалидным месяцем'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                INVALID_MONTH['number'],
                INVALID_MONTH['month'],
                INVALID_MONTH['year'],
                INVALID_MONTH['owner'],
                INVALID_MONTH['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке под полем "Месяц"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "Нет ни одной ошибки!"
            assert any("Неверно указан срок" in e for e in errors), f"Нет ожидаемой ошибки: {errors}"

    @allure.title('Просроченная карта (кредит)')
    def test_expired_card_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнение формы оплаты просроченной картой'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                EXPIRED_CARD['number'],
                EXPIRED_CARD['month'],
                EXPIRED_CARD['year'],
                EXPIRED_CARD['owner'],
                EXPIRED_CARD['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке под полем "Год"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "Нет ни одной ошибки!"
            assert any("Истёк срок" in e for e in errors), f"Нет ожидаемой ошибки: {errors}"

    @allure.title('Неверный срок действия карты (кредит)')
    def test_invalid_year_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнение формы оплаты с невалидным годом'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                INVALID_YEAR['number'],
                INVALID_YEAR['month'],
                INVALID_YEAR['year'],
                INVALID_YEAR['owner'],
                INVALID_YEAR['cvc']
            )

        with allure.step('Отправить форму оплаты'):
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке под полем "Год"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "Нет ни одной ошибки!"
            assert any("Неверно указан срок" in e for e in errors), f"Нет ожидаемой ошибки: {errors}"