from typing import Self


class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description

        if price <= 0:
            raise ValueError("Цена должна быть положительной")

        self.price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, product_data: dict) -> Self:
        """Создаёт товар на основании словаря."""
        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )

    @property
    def price(self) -> float:
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Устанавливает цену, если она положительная."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            # print(f'{self.name}: {self.__price}')
        else:
            self.__price = new_price


# if __name__ == "__main__":
#     product_1 = Product("Ноутбук", "Для работы", -75000.50, 10)
#     product_2 = Product("Мышь", "Беспроводная", 1500.90, 25)
#
#     print(product_1.price)
#     print(product_1.name)
#
#     product_data = {
#         "name": "Телефон",
#         "description": "Смартфон",
#         "price": -50000,
#         "quantity": 10
#     }
#
#     product_3 = Product.new_product(product_data)
#     print(product_3)
#
#     print(product_3.name)
#     print(product_3.description)
#     print(product_3.price)
#     print(product_3.quantity)
