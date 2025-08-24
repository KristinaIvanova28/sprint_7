
import requests
import time
from generators import (
    random_first_name,
    random_last_name,
    random_address,
    random_metro_station_id,
    random_phone,
    random_comment,
    random_login,
    random_password,
    fake
)


class CourierData:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

    @staticmethod
    def register_new_courier(retries=3, delay=2):
        """
        Регистрирует нового курьера с повторными попытками
        """
        for attempt in range(retries):
            login = random_login()
            password = random_password()
            first_name = random_first_name()

            payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }

            try:
                response = requests.post(f"{CourierData.BASE_URL}/courier", data=payload, timeout=10)
                if response.status_code == 201:
                    return [login, password, first_name]
                elif response.status_code == 409:
                    print(f"[Попытка {attempt + 1}] Логин '{login}' уже занят. Повтор...")
                    continue  # попробуем другой логин
                else:
                    print(f"[Попытка {attempt + 1}] Ошибка {response.status_code}: {response.text}")
            except requests.exceptions.RequestException as e:
                print(f"[Попытка {attempt + 1}] Ошибка сети: {e}")

            if attempt < retries - 1:
                time.sleep(delay)

        return []  # после всех попыток не получилось

    @staticmethod
    def delete_courier_by_login(login, password):
        """Удаляет курьера по логину и паролю"""
        try:
            login_response = requests.post(
                f"{CourierData.BASE_URL}/courier/login",
                data={"login": login, "password": password},
                timeout=10
            )
            if login_response.status_code == 200:
                courier_id = login_response.json()["id"]
                requests.delete(f"{CourierData.BASE_URL}/courier/{courier_id}", timeout=10)
        except:
            pass  # игнорируем ошибки удаления

    @staticmethod
    def get_default_order_payload():
        """Возвращает шаблон тела заказа с фейковыми данными"""
        return {
            "firstName": random_first_name(),
            "lastName": random_last_name(),
            "address": random_address(),
            "metroStation": random_metro_station_id(),
            "phone": random_phone(),
            "rentTime": fake.random_int(1, 10),
            "deliveryDate": fake.date_this_month().strftime("%Y-%m-%d"),
            "track": None,
            "color": [],
            "comment": random_comment(),
            "courierId": None
        }