
from faker import Faker

fake = Faker()


def random_first_name():
    return fake.first_name()


def random_last_name():
    return fake.last_name()


def random_address():
    return fake.address().replace('\n', ', ')


def random_metro_station_id():
    """API ожидает числовой ID станции метро"""
    return fake.random_int(min=1, max=20)


def random_phone():
    return f"+7{fake.msisdn()[3:11]}"


def random_comment():
    return fake.sentence(nb_words=6)


def random_login():
    return fake.user_name()


def random_password():
    return fake.password(length=10)


# Экспортируем fake, чтобы можно было импортировать в data.py
__all__ = [
    'fake',
    'random_first_name',
    'random_last_name',
    'random_address',
    'random_metro_station_id',
    'random_phone',
    'random_comment',
    'random_login',
    'random_password'
]