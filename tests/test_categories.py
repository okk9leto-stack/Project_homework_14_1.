from src.categories import Category
from src.products import Product


def test_category_init(products):  # @pytest.fixture
    """Проверка инициализации"""
    category = Category("Электроника", "Техника и аксессуары", products)

    assert category.name == "Электроника"
    assert category.description == "Техника и аксессуары"
    assert category.products == products


def test_category_empty_products():
    """Проверка пустого списка товаров"""
    category = Category(name="Электроника", description="Техника и аксессуары")

    assert category.products == []


def test_category_count():
    """Проверка подсчёта категорий"""
    count_before = Category.category_count

    Category("Электроника", "Техника", [])

    assert Category.category_count == count_before + 1


def test_product_count(products):  # @pytest.fixture
    """Проверка подсчёта товаров"""
    count_before = Category.product_count

    Category("Электроника", "Техника", products)
    assert Category.product_count == count_before + len(products)


def test_category_products_are_independent():
    """Проверка независимости списков товаров разных категорий"""
    category_1 = Category("Электроника", "Техника")
    category_2 = Category("Бытовая техника", "Техника для дома")

    category_1.products.append(Product("Ноутбук", "Для работы", 75000.50, 10))

    assert len(category_1.products) == 1
    assert len(category_2.products) == 0
