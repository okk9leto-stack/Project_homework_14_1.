from src.categories import Category
from src.products import Product
from src.utils import load_categories_from_json


def test_load_categories_from_json(json_file):  # @pytest.fixture
    count_categories_before = Category.category_count
    count_products_before = Category.product_count

    categories = load_categories_from_json(json_file)

    # Проверка количества категорий:
    assert len(categories) == 2

    # Проверяем загрузку классов категорий:
    assert isinstance(categories[0], Category)
    assert isinstance(categories[1], Category)

    # Проверяем инициализацию Category:
    category = categories[0]

    assert category.name == "Смартфоны"
    assert category.description == "Мобильные телефоны"
    assert len(category._Category__products) == 2  # тут проверка приватного

    # Проверяем инициализацию Product:
    product = category._Category__products[0]  # тут проверка приватного

    assert isinstance(product, Product)
    assert product.name == "Samsung"
    assert product.description == "256GB"
    assert product.price == 180000.0
    assert product.quantity == 5

    # Проверка счётчиков
    assert Category.category_count == count_categories_before + 2
    assert Category.product_count == count_products_before + 3
