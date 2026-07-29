from decimal import Decimal
from pricing import calculate_discount, calculate_total


def test_no_discount_below_threshold():
    assert calculate_discount(Decimal("99.99")) == Decimal("0.00")


def test_discount_at_threshold():
    assert calculate_discount(Decimal("100.00")) == Decimal("10.0000")


def test_discount_above_threshold():
    assert calculate_total(Decimal("150.00")) == Decimal("135.0000")
