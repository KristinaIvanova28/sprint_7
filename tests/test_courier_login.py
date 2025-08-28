import pytest
import requests
import allure
from data import CourierData, Urls


@allure.epic("Авторизация курьера")
class TestCourierLogin:

    @allure.feature("Логин")
    @allure.title("Успешный вход в систему")
    def test_login_success(self, courier_credentials):
        login, password = courier_credentials
        with allure.step(f"Отправка запроса на логин с логином: {login}"):
            payload = {"login": login, "password": password}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN_COURIER}", data=payload)

        with allure.step("Проверка: статус 200 и есть id"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.feature("Логин")
    @allure.title("Ошибка при отсутствии {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_missing_required_field(self, courier_credentials, field):
        login, password = courier_credentials
        payload = {"login": login, "password": password}
        payload.pop(field)

        with allure.step(f"Отправка запроса без поля: {field}"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN_COURIER}", data=payload)

        with allure.step("Проверка: статус 400 и сообщение об ошибке"):
            assert response.status_code == 400
            assert "недостаточно данных для входа" in response.json()["message"].lower()

    @allure.feature("Логин")
    @allure.title("Ошибка при неверном пароле")
    def test_login_with_wrong_password(self, courier_credentials):
        login, _ = courier_credentials
        with allure.step(f"Попытка входа с неправильным паролем для логина: {login}"):
            payload = {"login": login, "password": "wrong_password"}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN_COURIER}", data=payload)

        with allure.step("Проверка: статус 404 и сообщение 'учетная запись не найдена'"):
            assert response.status_code == 404
            assert "учетная запись не найдена" in response.json()["message"].lower()

    @allure.feature("Логин")
    @allure.title("Ошибка при неверном логине")
    def test_login_with_wrong_login(self, courier_credentials):
        _, password = courier_credentials
        with allure.step("Попытка входа с несуществующим логином"):
            payload = {"login": "nonexistent_user", "password": password}
            response = requests.post(f"{Urls.BASE_URL}{Urls.LOGIN_COURIER}", data=payload)

        with allure.step("Проверка: статус 404 и сообщение 'учетная запись не найдена'"):
            assert response.status_code == 404
            assert "учетная запись не найдена" in response.json()["message"].lower()