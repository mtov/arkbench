from copy import deepcopy
from decimal import Decimal

import pytest

from orders import calculate_subtotal
from reports import sales_report


def test_calculate_subtotal_accepts_float_prices():
    items = [{"price": 1.005, "quantity": 1}]

    assert calculate_subtotal(items) == Decimal("1.01")


def test_calculate_subtotal_rounds_decimal_strings_half_up():
    items = [{"price": "10.999", "quantity": 1}]

    assert calculate_subtotal(items) == Decimal("11.00")


def test_calculate_subtotal_normalizes_each_price_before_multiplication():
    items = [{"price": "2.345", "quantity": 2}]

    assert calculate_subtotal(items) == Decimal("4.70")


@pytest.mark.parametrize(
    "price",
    ["", "invalid", "10,50", True, -1, "-0.01", Decimal("-0.01"), Decimal("NaN")],
)
def test_calculate_subtotal_rejects_invalid_or_negative_prices(price):
    with pytest.raises(ValueError):
        calculate_subtotal([{"price": price, "quantity": 1}])


def test_calculate_subtotal_does_not_modify_items():
    items = [
        {"price": "2.345", "quantity": 2},
        {"price": 1.5, "quantity": 1},
    ]
    original = deepcopy(items)

    calculate_subtotal(items)

    assert items == original


def test_sales_report_uses_normalized_prices():
    orders = [
        {"items": [{"price": "2.345", "quantity": 1}]},
        {"items": [{"price": 1.5, "quantity": 1}]},
    ]

    assert sales_report(orders) == {
        "order_count": 2,
        "total": Decimal("3.85"),
        "formatted_total": "$3.85",
    }


def test_sales_report_does_not_modify_orders():
    orders = [{"items": [{"price": "2.345", "quantity": 1}]}]
    original = deepcopy(orders)

    sales_report(orders)

    assert orders == original
