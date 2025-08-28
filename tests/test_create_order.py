import pytest
import requests
import allure
from data import CourierData, Urls


@allure.epic("Управление заказами")
class TestCreateOrder:

    @allure.feature("Создание заказа")
    @allure.title("Создание заказа с цветом: {color}")
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors(self, color):
        payload = CourierData.get_default_order_payload()
        payload["color"] = color

        with allure.step(f"Создание заказа с цветом: {color or 'не указан'}"):
            response = requests.post(f"{Urls.BASE_URL}{Urls.CREATE_ORDER}", json=payload)

        with allure.step("Проверка: статус 201 и наличие номера трека"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
            response_json = response.json()
            assert "track" in response_json, "В ответе должен быть номер трека"
            assert isinstance(response_json["track"], int), "Номер трека должен быть числом"