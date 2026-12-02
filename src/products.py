class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


# if __name__ == "__main__":
#     product_1 = Product("Ноутбук", "Для работы", 75000.50, 10)
#     product_2 = Product("Мышь", "Беспроводная", 1500.90, 25)
#
#     print(product_1.name)
#     print(product_2.name)
