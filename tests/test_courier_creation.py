import pytest
import requests
import allure
from data import CourierData, Urls
from generators import random_login, random_password, random_first_name


@allure.epic("Управление курьерами")
class TestCourierCreation:

    @allure.feature("Создание курьера")
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        login = random_login()
        password = random_password()
        first_name = random_first_name()

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        with allure.step(f"Регистрация курьера с логином: {login}"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.CREATE_COURIER}", data=payload)

        with allure.step("Проверка: статус 201 и ответ {'ok': True}"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
            assert response.json() == {"ok": True}

    @allure.feature("Создание курьера")
    @allure.title("Нельзя создать курьера с существующим логином")
    def test_create_duplicate_courier(self, create_courier):
        login, password, _ = create_courier
        payload = {
            "login": login,
            "password": random_password(),
            "firstName": random_first_name()
        }

        with allure.step(f"Попытка регистрации с уже существующим логином: {login}"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.CREATE_COURIER}", data=payload)

        with allure.step("Проверка: статус 409 и сообщение об ошибке"):
            assert response.status_code == 409, f"Ожидался 409, получен {response.status_code}"
            assert "логин уже используется" in response.json()["message"].lower()

    @allure.feature("Создание курьера")
    @allure.title("Ошибка при отсутствии обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_missing_required_field(self, field):
        payload = {
            "login": random_login(),
            "password": random_password(),
            "firstName": random_first_name()
        }
        payload.pop(field)

        with allure.step(f"Отправка запроса без поля: {field}"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.CREATE_COURIER}", data=payload)

        with allure.step("Проверка: статус 400 и сообщение об ошибке"):
            assert response.status_code == 400, f"Ожидался 400, получен {response.status_code}"
            assert "недостаточно данных" in response.json()["message"].lower()

    @allure.feature("Создание курьера")
    @allure.title("Поле firstName — не обязательное")
    def test_create_courier_missing_firstName(self):
        payload = {
            "login": random_login(),
            "password": random_password()
        }

        with allure.step("Отправка запроса без поля firstName"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.CREATE_COURIER}", data=payload)

        with allure.step("Проверка: статус 201, даже если firstName отсутствует"):
            assert response.status_code == 201, "Ожидался успех при отсутствии firstName"
            assert response.json() == {"ok": True}