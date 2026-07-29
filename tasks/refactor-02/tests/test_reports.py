from decimal import Decimal
from reports import format_order_total


def test_format_order_total():
    order = {"id": 10, "total": Decimal("40.00")}
    assert format_order_total(order) == "Order 10: $40.00"
