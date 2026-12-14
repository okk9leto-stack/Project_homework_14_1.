import pytest

from src.products import Product


def test_product_init_1():
    """Проверка инициализации"""
    product = Product("Ноутбук", "Ноутбук для работы", 75000.50, 10)

    assert product.name == "Ноутбук"
    assert product.description == "Ноутбук для работы"
    assert product.price == 75000.50
    assert product.quantity == 10


def test_new_product():
    """Проверка создания товара через classmethod."""
    product_data = {"name": "Телефон", "description": "Смартфон", "price": 50000, "quantity": 5}

    product = Product.new_product(product_data)

    assert isinstance(product, Product)
    assert product.name == "Телефон"
    assert product.description == "Смартфон"
    assert product.price == 50000
    assert product.quantity == 5


def test_product_price_setter():
    """Проверка изменения цены товара."""
    product = Product("Ноутбук", "Для работы", 75000.50, 10)

    product.price = 80000

    assert product.price == 80000


def test_product_price_setter_zero(capsys):
    """Проверка установки нулевой цены."""
    product = Product("Ноутбук", "Для работы", 75000.50, 10)

    product.price = 0

    assert product.price == 75000.50
    assert capsys.readouterr().out == ("Цена не должна быть нулевая или отрицательная\n")


def test_product_price_setter_negative(capsys):
    """Проверка установки отрицательной цены."""
    product = Product("Ноутбук", "Для работы", 75000.50, 10)

    product.price = -77000

    assert product.price == 75000.50
    assert capsys.readouterr().out == ("Цена не должна быть нулевая или отрицательная\n")


def test_product_init_negative_price():
    """Проверка создания товара с отрицательной ценой."""
    with pytest.raises(ValueError):
        Product("Ноутбук", "Для работы", -1000, 10)


def test_product_init_zero_price():
    """Проверка создания товара с нулевой ценой."""
    with pytest.raises(ValueError):
        Product("Ноутбук", "Для работы", 0, 10)
