import pytest
from data import CourierData


@pytest.fixture
def create_courier():
    """
    Фикстура создаёт нового курьера.
    Если не удалось — падает с понятным сообщением, но без assert.
    """
    login, password, first_name = "", "", ""
    registration_data = CourierData.register_new_courier()

    if len(registration_data) != 3:
        pytest.fail("Не удалось зарегистрировать курьера: register_new_courier вернул пустой список")

    login, password, first_name = registration_data

    yield registration_data

    # Удаляем курьера после теста
    CourierData.delete_courier_by_login(login, password)

@pytest.fixture
def courier_credentials(create_courier):
    """
    Возвращает только логин и пароль курьера.
    Полезно для тестов логина.
    """
    login, password, _ = create_courier
    return login, password