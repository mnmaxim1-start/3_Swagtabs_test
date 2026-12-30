import allure
from src.pages.base_page import BasePage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from src.utils.constans import TRUELOGIN, TRUEPASSWORD, CANCEL_TEXT, BLOCK_TEXT, EMPTY_TEXT, LOGINUSER

class AuthPage(BasePage):
    BASE_URL = 'https://www.saucedemo.com/'
    login = (By.CSS_SELECTOR, '#user-name')
    password = (By.CSS_SELECTOR, '#password')
    button = (By.CSS_SELECTOR, '#login-button')
    error_text = (By.CSS_SELECTOR, '[data-test="error"]')
    new_site = (By.CSS_SELECTOR, "[data-test='title']")

    def go_to_url(self):
        self.selenium.get(self.BASE_URL)

    def get_title(self):
        assert 'Swag Labs' in self.selenium.title
        allure.attach('Swag Labs', '=', self.selenium.title)

    def checking_elements(self):
        username_field = self.wait_visibility(self.login)
        if username_field.is_displayed:
            allure.attach("Отображается поле 'Username'")
        else:
            allure.attach("Не отображается поле 'Username'")
        password_field = self.wait_visibility(self.password)
        if password_field.is_displayed:
            allure.attach("Отображается поле 'Password'")
        else:
            allure.attach("Не отображается поле 'Password'")
        button = self.wait_visibility(self.button)
        if button.is_displayed:
            allure.attach("Отображается кнопка 'Login'")
        else:
            allure.attach("Не отображается кнопка 'Login'")

    def input_login(self, login_auth=TRUELOGIN):
        login = self.wait_visibility(self.login)
        login.send_keys(login_auth)

    def input_password(self, password_auth=TRUEPASSWORD):
        password = self.wait_visibility(self.password)
        password.send_keys(password_auth)

    def assert_login(self, login_auth=TRUELOGIN):
        input_element = self.wait_visibility(self.login)
        actual_value = input_element.get_attribute('value')
        assert actual_value == login_auth

    def assert_password(self, password_auth=TRUEPASSWORD):
        input_element = self.wait_visibility(self.password)
        actual_value = input_element.get_attribute('value')
        assert actual_value == password_auth

    def click_button(self):
        button = self.wait_visibility(self.button)
        button.click()

    def assert_off_auth(self):
        element = self.wait_visibility(self.error_text)
        message_text = element.text
        if CANCEL_TEXT in message_text:
            allure.attach('Отображается сообщение о неправильном вводе значений в полях')
        elif BLOCK_TEXT in message_text:
            allure.attach('Отображается сообщение о недоступе заблокированному пользователю')
        elif EMPTY_TEXT in message_text:
            allure.attach('Отображается сообщение о необходимости ввода значений')

    def wait_open_new_tab(self):
        WebDriverWait(self.selenium, 10).until(lambda d: len(d.window_handles)>1)

    def assert_open_new_tab(self):
        open = self.wait_visibility(self.new_site)
        assert 'Product' in open.text

