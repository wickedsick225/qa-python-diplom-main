import pytest
import allure
from .data import generate_user, EMPTY_FIELDS_USER
from .helpers import ApiHelper

@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        user = generate_user()
        response = ApiHelper.register_user(user)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self):
        user = generate_user()
        ApiHelper.register_user(user)
        response = ApiHelper.register_user(user) 
        assert response.status_code == 403

    @allure.title("Создание пользователя без обязательных полей")
    def test_create_user_with_missing_fields(self):
        response = ApiHelper.register_user(EMPTY_FIELDS_USER)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"
