from src.products import Product


def test_product_init_1():
    """Проверка инициализации"""
    product = Product("Ноутбук", "Ноутбук для работы", 75000.50, 10)

    assert product.name == "Ноутбук"
    assert product.description == "Ноутбук для работы"
    assert product.price == 75000.50
    assert product.quantity == 10
