from src.products import Product


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product] | None = None) -> None:
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает список товаров категории в виде строк."""
        return "\n".join(
            f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт." for product in self.__products
        )


# if __name__ == "__main__":
#     product_1 = Product("Ноутбук", "Для работы", 75000.50, 10)
#     product_2 = Product("Мышь", "Беспроводная", 1500.90, 25)
#     product_3 = Product("Клавиатура", "Механическая", 5000.00, 15)
#
#     category_1 = Category(
#         "Электроника",
#         "Техника и аксессуары",
#         [product_1, product_2, product_3]
#     )
#
#     category_2 = Category(
#         "Бытовая техника",
#         "Техника для дома",
#         [product_1,]
#     )
#
#     print(Category.category_count)
#     print(Category.product_count)
#
#     print (category_2._Category__products)  # так делать не нужно. Это обход механизма инкапсуляции.
#
#     print(category_2.products)  # тут уже обращаемся к @property def products(self)
#     product_4 = Product("Телефон", "Смартфон", 50000, 10)
#     category_2.add_product(product_4)
#     print()
#
#     print(Category.product_count)
#     print(category_2.products)
