from src.products import Product


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product] | None = None) -> None:
        self.name = name
        self.description = description
        self.products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.products)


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
#         [product_1, product_2]
#     )
#
#     print(Category.category_count)
#     print(Category.product_count)
