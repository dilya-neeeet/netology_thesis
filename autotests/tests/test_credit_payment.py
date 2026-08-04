import time

import allure
from pages.main_page import MainPage
from pages.payment_page import PaymentPage
from data.test_data import APPROVED_CARD, DECLINED_CARD, INVALID_CARD_NUM, INVALID_YEAR, INVALID_MONTH, EXPIRED_CARD, CYRILLIC_NAME, NUM_NAME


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

        with allure.step('Проверка сообщения об успехе'):
            assert payment_page.get_success_message(), f"Сообщение об успехе не отобразилось"

        with allure.step('Проверка статуса в БД'):
            with db_connection.cursor() as cursor:
                assert check_db_status(cursor, "APPROVED", "credit_request_entity"), "Статус APPROVED не найден в БД"

        with allure.step('Проверка, что номер карты не сохраняется в БД'):
            with allure.step('Проверка, что номер карты не сохраняется в БД'):
                with db_connection.cursor() as cursor:
                    cursor.execute("DESCRIBE payment_entity")
                    columns = [col[0] for col in cursor.fetchall()]
                    assert 'card_number' not in columns and 'card' not in [c for c in columns if 'card' in c.lower()], "Данные карты сохранены в БД!"
                    
    @allure.title('Оплата в кредит отклонена')
    def test_declined_credit(self, driver, db_connection):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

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

        with allure.step('Проверка сообщения об ошибке'):
            assert payment_page.get_error_message(), "Сообщение об ошибке не появилось"

        with allure.step('Проверка статуса в БД'):
            with db_connection.cursor() as cursor:
                assert check_db_status(cursor, "DECLINED", "credit_request_entity"), "Статус DECLINED не найден в БД"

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

        with allure.step('Проверка сообщения об ошибке под полем "Номер карты"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "Нет ни одной ошибки!"
            assert any("Неверный номер карты" in e for e in errors), f"Нет ожидаемой ошибки: {errors}"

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

    @allure.title('Пустая форма (кредит)')
    def test_empty_form_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Оставить все поля пустыми и отправить форму'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form("", "", "", "", "")
            payment_page.submit()

        with allure.step('Проверка ошибок валидации под каждым полем'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) >= 5, f"❌ Ожидалось минимум 5 ошибок, найдено: {len(errors)}"
            assert any("заполните" in e.lower() or "обязательно" in e.lower() or "поле" in e.lower() for e in errors), \
                f"❌ Ожидались сообщения о необходимости заполнения полей, найдены: {errors}"

    @allure.title('Имя владельца кириллицей (кредит)')
    def test_owner_cyrillic_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнить форму с именем владельца кириллицей'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                CYRILLIC_NAME['number'],
                CYRILLIC_NAME['month'],
                CYRILLIC_NAME['year'],
                CYRILLIC_NAME['owner'],
                CYRILLIC_NAME['cvc']
            )
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке под полем "Владелец"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "❌ Не найдено ни одной ошибки!"
            assert any(
                "Неверный формат" in e for e in errors), f"❌ Ожидалась ошибка 'Неверный формат', найдены: {errors}"

    @allure.title('Имя владельца с цифрами (кредит)')
    def test_owner_with_digits_credit(self, driver):
        with allure.step('Открыть главную страницу'):
            main_page = MainPage(driver)
            main_page.open()

        with allure.step('Нажать кнопку "Купить в кредит"'):
            main_page.click_credit()

        with allure.step('Заполнить форму с именем владельца, содержащим цифры'):
            payment_page = PaymentPage(driver)
            payment_page.fill_form(
                NUM_NAME['number'],
                NUM_NAME['month'],
                NUM_NAME['year'],
                NUM_NAME['owner'],
                NUM_NAME['cvc']
            )
            payment_page.submit()

        with allure.step('Проверка сообщения об ошибке под полем "Владелец"'):
            errors = payment_page.get_all_visible_errors()
            assert len(errors) > 0, "❌ Не найдено ни одной ошибки!"
            assert any(
                "Неверный формат" in e for e in errors), f"❌ Ожидалась ошибка 'Неверный формат', найдены: {errors}"
