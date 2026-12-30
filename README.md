# Тестирование авторизации


## Требования
    - Python 3.10+
    - pip
    - Chrome
    - Docker 

## Установка Miniconda (если не установлен)
   - Скачайте установщик с официального сайта - https://www.anaconda.com/docs/getting-started/miniconda/main
   - Следуйте инструкциям установщика.

## Клонировать репозиторий
   '''bash
   git clone https://gitlab.skillbox.ru/maksim_martynenko/swaglabs-test.git

## Запустить через Docker
1. Собрать Docker-образ
   '''bash
   docker build -t test_auth_1 .
2. Запустить контейнер
   '''bash
   docker run --rm test_auth_1
3. Запустить тесты
   '''bash
   docker run --rm test_auth_1 pytest ./tests/

## Установка зависимостей (без Docker)

1. Создайте окружение:
   ```bash
   conda env create -f environment.yml
   conda activate test_auth_1  
2. Установите зависимости:
   pip install -r requirements.txt

## Запуск тестов
   
1. Выполните:
pytest tests/test_auth.py -v --alluredir=allure-results

2. Сгенерируйте отчёт Allure:
allure serve allure-results

## Ожидаемые результаты выполненных тестов
   - test_auth_page → PASS (переход на страницу товаров)
   - test_auth_false_password → PASS (сообщение об ошибке ввода значений)
   - test_auth_block_login → PASS (сообщение о блокировке в авторизации пользователя)
   - test_auth_empty_field → PASS (сообщение о заполнении пустых полей)
   - test_auth_wait_open → PASS (загрузка несмотря на длительную задержку)