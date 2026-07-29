from decimal import Decimal
from reports import export_orders_csv


def test_export_one_order():
    orders = [
        {
            "id": 1,
            "customer": {"name": "Alice"},
            "items": [{"quantity": 2}],
            "total": Decimal("40.00"),
        }
    ]
    assert export_orders_csv(orders) == (
        "order_id,customer_name,item_count,total\r\n"
        "1,Alice,2,40.00\r\n"
    )
