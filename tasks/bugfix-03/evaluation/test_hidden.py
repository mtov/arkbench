from decimal import Decimal
from pricing import calculate_discount, calculate_total
from orders import order_total


def test_zero_subtotal():
    assert calculate_discount(Decimal("0.00")) == Decimal("0.00")


def test_just_above_threshold():
    assert calculate_discount(Decimal("100.01")) == Decimal("10.0010")


def test_order_total_uses_discount():
    items = [
        {"unit_price": Decimal("50.00"), "quantity": 2},
    ]
    assert order_total(items) == Decimal("90.0000")
