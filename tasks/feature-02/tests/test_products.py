from decimal import Decimal
from products import sort_products_by_price


PRODUCTS = [
    {"name": "B", "price": Decimal("20.00")},
    {"name": "A", "price": Decimal("10.00")},
    {"name": "C", "price": Decimal("30.00")},
]


def test_sort_ascending():
    result = sort_products_by_price(PRODUCTS)
    assert [product["name"] for product in result] == ["A", "B", "C"]


def test_sort_descending():
    result = sort_products_by_price(PRODUCTS, descending=True)
    assert [product["name"] for product in result] == ["C", "B", "A"]
