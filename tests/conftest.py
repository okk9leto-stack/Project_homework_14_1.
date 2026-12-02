import json

import pytest

from src.products import Product


@pytest.fixture
def products():
    return [Product("Ноутбук", "Ноутбук для работы", 75000.50, 10), Product("Мышь", "Беспроводная", 1500.90, 25)]


@pytest.fixture
def json_file(tmp_path):
    data = [
        {
            "name": "Смартфоны",
            "description": "Мобильные телефоны",
            "products": [
                {"name": "Samsung", "description": "256GB", "price": 180000.0, "quantity": 5},
                {"name": "Iphone", "description": "512GB", "price": 210000.0, "quantity": 8},
            ],
        },
        {
            "name": "Телевизоры",
            "description": "Техника для дома",
            "products": [{"name": "QLED", "description": "4K", "price": 123000.0, "quantity": 7}],
        },
    ]

    file_path = tmp_path / "products.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)

    return file_path
