import requests
import allure
from data import CourierData, Urls


@allure.epic("Управление заказами")
class TestGetOrders:

    @allure.feature("Получение списка заказов")
    @allure.title("Получение списка всех заказов")
    def test_get_orders_list(self):
        with allure.step("Отправка GET-запроса на получение списка заказов"):
            response = requests.get(f"{Urls.BASE_URL}{Urls.GET_ORDERS}")

        with allure.step("Проверка: статус 200 и наличие списка заказов"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
            response_json = response.json()
            assert "orders" in response_json, "В ответе должно быть поле 'orders'"
            assert isinstance(response_json["orders"], list), "Поле 'orders' должно быть списком"