# 🛵 API Тестирование — Яндекс.Самокат

Этот проект содержит **автоматизированные тесты API** сервиса **Яндекс.Самокат**, выполненные в рамках учебного проекта.

Тесты покрывают ключевые сценарии:
- Создание и авторизация курьера
- Создание заказа с разными цветами
- Получение списка заказов

Проект использует `pytest`, `requests`, `faker` и генерирует отчёты с помощью **Allure Framework**.

---

## 📁 Структура проекта
Sprint_7/
├── pytest.ini # Конфигурация pytest
├── requirements.txt # Зависимости
├── generators.py # Генераторы фейковых данных (Faker)
├── data.py # Работа с API: регистрация, удаление курьера
├── conftest.py # Фикстуры для pytest
├── tests/ # Папка с тестами
│ ├── test_courier_creation.py
│ ├── test_courier_login.py
│ ├── test_create_order.py
│ └── test_get_orders.py
└── .gitignore

---

## 🧰 Технологии

- **Python 3.9+**
- **pytest** — фреймворк для тестирования
- **requests** — HTTP-запросы к API
- **Faker** — генерация реалистичных тестовых данных
- **Allure** — генерация красивых отчётов
- **pytest-rerunfailures** — перезапуск упавших тестов (для нестабильных API)

---

## ⚙️ Установка и запуск

### 1. Клонируй репозиторий

```bash
git clone https://github.com/ваш-юзернейм/Sprint_7.git
cd Sprint_7

### 2. Создай и активируй виртуальное окружение
python -m venv venv
source venv/bin/activate    # macOS / Linux
# Или на Windows:
# venv\Scripts\activate

### 3. Установи зависимости
pip install -r requirements.txt

### 4. Запусти тесты
# Простой запуск
pytest -v

# С перезапуском упавших тестов (рекомендуется для нестабильного API)
pytest -v --reruns 3 --reruns-delay 2

📄 Документация API
Официальная документация:
👉 qa-scooter.praktikum-services.ru/docs/

