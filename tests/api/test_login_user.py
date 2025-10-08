import pytest
import allure
from .data import generate_user, INVALID_USER
from .helpers import ApiHelper

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user(self):
        user = generate_user()
        ApiHelper.register_user(user)
        response = ApiHelper.login_user({
            "email": user["email"],
            "password": user["password"]
        })
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Неуспешный вход с неверными данными")
    def test_login_invalid_user(self):
        response = ApiHelper.login_user(INVALID_USER)
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
