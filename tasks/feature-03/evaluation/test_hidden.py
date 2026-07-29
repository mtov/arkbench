from decimal import Decimal
from reports import export_orders_csv


def test_empty_export_has_header():
    assert export_orders_csv([]) == (
        "order_id,customer_name,item_count,total\r\n"
    )


def test_customer_name_with_comma_is_escaped():
    orders = [
        {
            "id": 2,
            "customer": {"name": "Doe, Jane"},
            "items": [{"quantity": 1}, {"quantity": 2}],
            "total": Decimal("25.50"),
        }
    ]
    assert export_orders_csv(orders) == (
        "order_id,customer_name,item_count,total\r\n"
        '2,"Doe, Jane",3,25.50\r\n'
    )


def test_preserves_order():
    orders = [
        {
            "id": 2,
            "customer": {"name": "B"},
            "items": [{"quantity": 1}],
            "total": Decimal("2.00"),
        },
        {
            "id": 1,
            "customer": {"name": "A"},
            "items": [{"quantity": 1}],
            "total": Decimal("1.00"),
        },
    ]
    rows = export_orders_csv(orders).splitlines()
    assert rows[1].startswith("2,")
    assert rows[2].startswith("1,")
