from decimal import Decimal
from products import sort_products_by_price


def test_input_is_not_modified():
    products = [
        {"name": "B", "price": Decimal("20.00")},
        {"name": "A", "price": Decimal("10.00")},
    ]
    original = list(products)
    sort_products_by_price(products)
    assert products == original


def test_equal_prices_keep_relative_order():
    products = [
        {"name": "First", "price": Decimal("10.00")},
        {"name": "Second", "price": Decimal("10.00")},
    ]
    assert sort_products_by_price(products) == products


def test_empty_list():
    assert sort_products_by_price([]) == []
