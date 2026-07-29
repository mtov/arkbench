from decimal import Decimal
import pytest
from filtering import filter_products_by_price


PRODUCTS = [
    {"name": "A", "price": Decimal("10.00")},
    {"name": "B", "price": Decimal("20.00")},
    {"name": "C", "price": Decimal("30.00")},
]


def test_maximum_only():
    result = filter_products_by_price(PRODUCTS, maximum=Decimal("20.00"))
    assert [product["name"] for product in result] == ["A", "B"]


def test_no_boundaries_returns_copy():
    result = filter_products_by_price(PRODUCTS)
    assert result == PRODUCTS
    assert result is not PRODUCTS


def test_invalid_range():
    with pytest.raises(ValueError):
        filter_products_by_price(
            PRODUCTS,
            minimum=Decimal("30.00"),
            maximum=Decimal("20.00"),
        )


def test_input_is_not_modified():
    original = list(PRODUCTS)
    filter_products_by_price(PRODUCTS, minimum=Decimal("20.00"))
    assert PRODUCTS == original
