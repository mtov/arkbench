from decimal import Decimal
from filtering import filter_products_by_price


PRODUCTS = [
    {"name": "A", "price": Decimal("10.00")},
    {"name": "B", "price": Decimal("20.00")},
    {"name": "C", "price": Decimal("30.00")},
]


def test_filter_with_both_boundaries():
    result = filter_products_by_price(
        PRODUCTS,
        minimum=Decimal("10.00"),
        maximum=Decimal("20.00"),
    )
    assert [product["name"] for product in result] == ["A", "B"]


def test_filter_with_minimum_only():
    result = filter_products_by_price(PRODUCTS, minimum=Decimal("20.00"))
    assert [product["name"] for product in result] == ["B", "C"]
