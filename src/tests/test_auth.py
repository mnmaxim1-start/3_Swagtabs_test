import allure
from src.pages.auth_page import AuthPage
from src.utils.constans import TRUELOGIN, TRUEPASSWORD, FALSEPASSWORD, BLOCKLOGIN, LOGINUSER

@allure.feature('Тестовое задание')
class TestExample:
    @allure.title('1. Проверка авторизации пользователя с валидными значениями')
    def test_auth_page(self, selenium):
        authpage = AuthPage(selenium)
        with allure.step('Перейти на страницу https://www.saucedemo.com'):
            authpage.go_to_url()
        with allure.step('Проверить корректность URL и отображение элементов'):
            authpage.get_title()
            authpage.checking_elements()
        with allure.step(f'Ввести в поле "Username" валиднон значение {TRUELOGIN}'):
            authpage.input_login()
        with allure.step(f'Ввести в поле "Password" валидное значение {TRUEPASSWORD}'):
            authpage.input_password()
        with allure.step('Проверить ввод введеных значений в полях "Username" и "Password"'):
            authpage.assert_login()
            authpage.assert_password()
        with allure.step('Нажать на кнопку "Login'):
            authpage.click_button()
        with allure.step('Проверка на открытие новой вкладки'):
            authpage.assert_open_new_tab()

    @allure.title('2. Проверка авторизации пользователя с невалидным паролем')
    def test_auth_false_password(self, selenium):
        authpage = AuthPage(selenium)
        with allure.step('Перейти на страницу https://www.saucedemo.com'):
            authpage.go_to_url()
        with allure.step('Проверить корректность URL и отображение элементов'):
            authpage.get_title()
            authpage.checking_elements()
        with allure.step(f'Ввести в поле "Username" валидное значение {TRUELOGIN}'):
            authpage.input_login()
        with allure.step(f'Ввести в поле "Password" невалидное значение {FALSEPASSWORD}'):
            authpage.input_password(password_auth=FALSEPASSWORD)
        with allure.step('Проверить ввод введеных значений в полях "Username" и "Password"'):
            authpage.assert_login()
            authpage.assert_password(password_auth=FALSEPASSWORD)
        with allure.step('Нажать на кнопку "Login'):
            authpage.click_button()
        with allure.step('Проверка на отображение сообщения о неправильном вводе значений'):
            authpage.assert_off_auth()

    @allure.title('3. Проверка авторизации заблокированного пользователя')
    def test_auth_block_login(self, selenium):
        authpage = AuthPage(selenium)
        with allure.step('Перейти на страницу https://www.saucedemo.com'):
            authpage.go_to_url()
        with allure.step('Проверить корректность URL и отображение элементов'):
            authpage.get_title()
            authpage.checking_elements()
        with allure.step(f'Ввести в поле "Username" значение {BLOCKLOGIN} (заблокированный пользователь)'):
            authpage.input_login(login_auth=BLOCKLOGIN)
        with allure.step(f'Ввести в поле "Password" валидное значение {TRUEPASSWORD}'):
            authpage.input_password()
        with allure.step('Проверить ввод введеных значений в полях "Username" и "Password"'):
            authpage.assert_login(login_auth=BLOCKLOGIN)
            authpage.assert_password()
        with allure.step('Нажать на кнопку "Login'):
            authpage.click_button()
        with allure.step('Проверка на отображение сообщения об отсутствии допуска заблокированному пользователю'):
            authpage.assert_off_auth()

    @allure.title('4. Проверка авторизации пользователя с пустыми значениями в полях')
    def test_auth_empty_field(self, selenium):
        authpage = AuthPage(selenium)
        with allure.step('Перейти на страницу https://www.saucedemo.com'):
            authpage.go_to_url()
        with allure.step('Проверить корректность URL и отображение элементов'):
            authpage.get_title()
            authpage.checking_elements()
        with allure.step('Нажать на кнопку "Login'):
            authpage.click_button()
        with allure.step('Проверка на отображения сообщения о необходимости ввода значений'):
            authpage.assert_off_auth()

    @allure.title('5. Проверка авторизации пользователя с валидными значениями и длительной задержкой')
    def test_auth_wait_open(self, selenium):
        authpage = AuthPage(selenium)
        with allure.step('Перейти на страницу https://www.saucedemo.com'):
            authpage.go_to_url()
        with allure.step('Проверить корректность URL и отображение элементов'):
            authpage.get_title()
            authpage.checking_elements()
        with allure.step(f'Ввести в поле "Username" валиднон значение {LOGINUSER}'):
            authpage.input_login(login_auth=LOGINUSER)
        with allure.step(f'Ввести в поле "Password" валидное значение {TRUEPASSWORD}'):
            authpage.input_password()
        with allure.step('Проверить ввод введеных значений в полях "Username" и "Password"'):
            authpage.assert_login(login_auth=LOGINUSER)
            authpage.assert_password()
        with allure.step('Нажать на кнопку "Login'):
            authpage.click_button()
        with allure.step('Проверка на открытие новой вкладки'):
            authpage.wait_open_new_tab
            authpage.assert_open_new_tab()
