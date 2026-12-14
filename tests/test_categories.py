from src.categories import Category
from src.products import Product


def test_category_init(products):  # @pytest.fixture
    """Проверка инициализации"""
    category = Category("Электроника", "Техника и аксессуары", products)

    assert category.name == "Электроника"
    assert category.description == "Техника и аксессуары"
    assert category._Category__products == products  # тут проверка приватного


def test_category_empty_products():
    """Проверка пустого списка товаров"""
    category = Category(name="Электроника", description="Техника и аксессуары")

    assert category._Category__products == []  # тут проверка приватного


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

    # для незащищенного
    # category_1.products.append(Product("Ноутбук", "Для работы", 75000.50, 10))

    # для приватного
    category_1.add_product(Product("Ноутбук", "Для работы", 75000.50, 10))

    assert len(category_1._Category__products) == 1  # тут проверка приватного
    assert len(category_2._Category__products) == 0  # тут проверка приватного


def test_add_product():
    """Проверка добавления товара в категорию."""
    category = Category("Электроника", "Техника")
    product = Product("Ноутбук", "Для работы", 75000.50, 10)

    count_before = Category.product_count

    category.add_product(product)

    assert category._Category__products == [product]
    assert Category.product_count == count_before + 1


def test_category_products_property():
    """Проверка формирования строк с товарами."""
    product_1 = Product("Ноутбук", "Для работы", 75000.50, 10)
    product_2 = Product("Мышь", "Беспроводная", 1500.90, 25)

    category = Category("Электроника", "Техника", [product_1, product_2])

    assert category.products == ("Ноутбук, 75000.5 руб. Остаток: 10 шт.\n" "Мышь, 1500.9 руб. Остаток: 25 шт.")


def test_category_products_empty():
    """Проверка свойства products для пустой категории."""
    category = Category("Электроника", "Техника")

    assert category.products == ""
