from decimal import Decimal
from formatting import format_price
from reports import format_order_total


def test_format_zero():
    assert format_price(Decimal("0.00")) == "$0.00"


def test_format_cents():
    assert format_price(Decimal("12.50")) == "$12.50"


def test_report_still_works():
    order = {"id": 7, "total": Decimal("12.50")}
    assert format_order_total(order) == "Order 7: $12.50"
