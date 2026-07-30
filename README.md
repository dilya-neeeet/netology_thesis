# Автотесты для aqa-shop

## Описание
Проект содержит автотесты для веб-приложения aqa-shop. Тесты проверяют сценарии оплаты по карте и в кредит, включая позитивные и негативные проверки.

## Инструкция по запуску

### 1. Клонирование репозитория
git clone https://github.com/dilya-neeeet/netology_thesis.git  
cd название-репозитория

### 2. Запуск Docker-контейнеров
docker-compose up -d
После запуска приложение будет доступно по адресу: http://localhost:8080

### 3. Настройка виртуального окружения Python
#### Перейдите в папку с автотестами:   
cd autotests  
#### Создайте виртуальное окружение:  
python -m venv venv  
#### Активируйте виртуальное окружение:  
Windows (Git Bash): source venv/Scripts/activate  
Windows (CMD): venv\Scripts\activate  
macOS / Linux: source venv/bin/activate  

### 4. Установка зависимостей
pip install -r requirements.txt

### 5. Запуск автотестов
**Запустить все тесты:** pytest tests/ -v  
**Запустить тесты для оплаты по карте:** pytest tests/test_payment.py -v  
**Запустить тесты для оплаты в кредит:** pytest tests/test_credit_payment.py -v  
**Запустить конкретный тест:** pytest tests/test_payment.py::TestPayment::test_successful_payment -v -s  

## Allure-отчёт
#### Для генерации отчёта выполните:  
pytest tests/ -v --alluredir=allure-results  
allure serve allure-results  

## Данные для тестирования
Карта 4444 4444 4444 4441 - APPROVED (успешная оплата)  
Карта 4444 4444 4444 4442 - DECLINED (отказ в оплате)  

## Структура проекта
autotests/  
├── config/          # Настройки подключения к БД  
├── data/            # Тестовые данные (карты, сообщения)  
├── pages/           # Page Object'ы (MainPage, PaymentPage)  
├── tests/           # Автотесты  
├── conftest.py      # Фикстуры для pytest  
├── requirements.txt # Зависимости Python  
└── pytest.ini       # Настройки pytest  