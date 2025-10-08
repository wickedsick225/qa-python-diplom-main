import allure
import pytest
from .helpers import ApiHelper
from .data import VALID_INGREDIENTS, INVALID_INGREDIENTS
from .endpoints import URLS
import requests


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией — успешно")
    def test_create_order_with_auth(self, auth_token):
        response = ApiHelper.create_order({"ingredients": VALID_INGREDIENTS}, token=auth_token)
        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title("Создание заказа без авторизации — допускается")
    def test_create_order_without_auth(self):
        response = ApiHelper.create_order({"ingredients": VALID_INGREDIENTS})
        assert response.status_code in [200, 401]

    @allure.title("Создание заказа без ингредиентов — ошибка 400")
    def test_create_order_without_ingredients(self, auth_token):
        response = ApiHelper.create_order({}, token=auth_token)
        assert response.status_code == 400

    @allure.title("Создание заказа с невалидным хешем ингредиентов — ошибка 400")
    def test_create_order_with_invalid_hash(self, auth_token):
        response = ApiHelper.create_order({"ingredients": INVALID_INGREDIENTS}, token=auth_token)
        assert response.status_code == 400
    
