import pytest
import allure
from unittest.mock import MagicMock
from burger import Burger

class TestBurger:
    @allure.title("Установка булки")
    @allure.description("Проверяем, что булка корректно сохраняется в объекте Burger.")
    def test_set_buns(self, mock_bun):
        with allure.step("Создаём бургер и устанавливаем булку"):
            burger = Burger()
            burger.set_buns(mock_bun)
        with allure.step("Проверяем, что булка установлена корректно"):
            assert burger.bun == mock_bun

    @allure.title("Добавление ингредиента")
    @allure.description("Проверяем, что ингредиент добавляется в список ингредиентов бургера.")
    def test_add_ingredient(self, mock_ingredients):
        burger = Burger()
        with allure.step("Добавляем ингредиент в бургер"):
            burger.add_ingredient(mock_ingredients[0])
        with allure.step("Проверяем, что ингредиент добавлен"):
            assert mock_ingredients[0] in burger.ingredients

    @allure.title("Удаление ингредиента")
    @allure.description("Проверяем, что ингредиент корректно удаляется по индексу.")
    def test_remove_ingredient(self, burger):
        with allure.step("Удаляем ингредиент по индексу 0"):
            burger.remove_ingredient(0)
        with allure.step("Проверяем, что ингредиентов стало меньше"):
            assert len(burger.ingredients) == 1

    @allure.title("Перемещение ингредиентов")
    @allure.description("Проверяем, что ингредиенты корректно меняются местами в списке.")
    @pytest.mark.parametrize("index, new_index", [(0, 1), (1, 0)])
    def test_move_ingredient(self, burger, index, new_index):
        with allure.step(f"Меняем местами ингредиенты {index} и {new_index}"):
            before = burger.ingredients.copy()
            burger.move_ingredient(index, new_index)
        with allure.step("Проверяем, что ингредиенты поменялись местами"):
            assert burger.ingredients[new_index] == before[index]

    @allure.title("Подсчёт итоговой цены")
    @allure.description("Проверяем, что цена вычисляется правильно: 2 булки + все ингредиенты.")
    def test_get_price(self, burger, mock_bun, mock_ingredients):
        with allure.step("Получаем цену бургера"):
            price = burger.get_price()
        with allure.step("Проверяем корректность расчёта (2*100 + 50 + 200 = 450)"):
            assert price == 450

    @allure.title("Формирование чека")
    @allure.description("Проверяем формат итогового чека с ингредиентами, булками и ценой.")
    def test_get_receipt(self, burger):
        with allure.step("Получаем чек"):
            receipt = burger.get_receipt()
        with allure.step("Проверяем содержимое чека"):
            assert "(==== black bun ====)" in receipt
            assert "= sauce hot sauce =" in receipt
            assert "= filling cutlet =" in receipt
            assert "Price: 450" in receipt