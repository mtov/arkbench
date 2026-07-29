from decimal import Decimal
from orders import create_order
from reports import summarize_items


def test_empty_items():
    assert create_order([])["subtotal"] == 0
    assert summarize_items([])["subtotal"] == 0


def test_quantity_greater_than_one():
    items = [{"unit_price": Decimal("12.50"), "quantity": 3}]
    assert create_order(items)["subtotal"] == Decimal("37.50")
    assert summarize_items(items)["subtotal"] == Decimal("37.50")
