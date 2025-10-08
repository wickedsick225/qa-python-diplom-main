import pytest
from .data import generate_user
from .helpers import ApiHelper


@pytest.fixture
def new_user():
    """Создаёт уникального пользователя перед тестом и удаляет после него."""
    user = generate_user()

    # Регистрируем пользователя
    response = ApiHelper.register_user(user)

    # Если email уже существует — пробуем ещё раз с новым
    if response.status_code in [403, 409]:
        user = generate_user()
        response = ApiHelper.register_user(user)

    assert response.status_code == 200, f"Ошибка регистрации: {response.text}"

    yield user  # отдаём тестам пользователя

    # teardown — удаляем пользователя, если регистрация была успешна
    token_response = ApiHelper.login_user({
        "email": user["email"],
        "password": user["password"]
    })
    if token_response.status_code == 200:
        token = token_response.json().get("accessToken")
        if token:
            ApiHelper.delete_user(token)


@pytest.fixture
def auth_token(new_user):
    """Логинится под новым пользователем и возвращает accessToken."""
    response = ApiHelper.login_user({
        "email": new_user["email"],
        "password": new_user["password"]
    })
    assert response.status_code == 200, f"Ошибка логина: {response.text}"
    return response.json()["accessToken"]
