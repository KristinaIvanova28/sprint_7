import pytest
from data import CourierData


@pytest.fixture
def create_courier():
    """
    Фикстура создаёт нового курьера перед тестом и удаляет после.
    Возвращает список: [login, password, first_name]
    """
    login, password, first_name = "", "", ""
    try:
        registration_data = CourierData.register_new_courier()
        assert len(registration_data) == 3, "Не удалось зарегистрировать курьера"
        login, password, first_name = registration_data
        yield registration_data
    finally:
        # Удаляем курьера после теста
        if login and password:
            CourierData.delete_courier_by_login(login, password)


@pytest.fixture
def courier_credentials(create_courier):
    """
    Возвращает только логин и пароль курьера.
    Полезно для тестов логина.
    """
    login, password, _ = create_courier
    return login, password