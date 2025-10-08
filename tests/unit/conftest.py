import pytest
import allure
from unittest.mock import MagicMock
from burger import Burger


@pytest.fixture
@allure.step("Создаём мок булки")
def mock_bun():
    bun = MagicMock()
    bun.get_name.return_value = "black bun"
    bun.get_price.return_value = 100
    return bun

@pytest.fixture
@allure.step("Создаём моки ингредиентов")
def mock_ingredients():
    ingredient1 = MagicMock()
    ingredient1.get_name.return_value = "hot sauce"
    ingredient1.get_price.return_value = 50
    ingredient1.get_type.return_value = "SAUCE"

    ingredient2 = MagicMock()
    ingredient2.get_name.return_value = "cutlet"
    ingredient2.get_price.return_value = 200
    ingredient2.get_type.return_value = "FILLING"

    return [ingredient1, ingredient2]

@pytest.fixture
@allure.step("Создаём бургер с булкой и ингредиентами")
def burger(mock_bun, mock_ingredients):
    burger = Burger()
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_ingredients[0])
    burger.add_ingredient(mock_ingredients[1])
    return burger