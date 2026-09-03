from decimal import Decimal

from orders import calculate_subtotal


def test_calculate_subtotal_accepts_decimal_prices():
    items = [
        {"price": Decimal("10.00"), "quantity": 2},
        {"price": Decimal("2.50"), "quantity": 3},
    ]

    assert calculate_subtotal(items) == Decimal("27.50")


def test_calculate_subtotal_accepts_integer_prices():
    items = [
        {"price": 12, "quantity": 2},
        {"price": Decimal("1.50"), "quantity": 1},
    ]

    assert calculate_subtotal(items) == Decimal("25.50")


def test_calculate_subtotal_accepts_decimal_strings():
    items = [{"price": "3.25", "quantity": 4}]

    assert calculate_subtotal(items) == Decimal("13.00")
