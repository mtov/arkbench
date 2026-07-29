from decimal import Decimal
from reports import group_sales_by_category


def test_group_two_categories():
    orders = [
        {
            "items": [
                {
                    "category": "books",
                    "unit_price": Decimal("20.00"),
                    "quantity": 2,
                },
                {
                    "category": "office",
                    "unit_price": Decimal("10.00"),
                    "quantity": 1,
                },
            ]
        }
    ]
    assert group_sales_by_category(orders) == {
        "books": Decimal("40.00"),
        "office": Decimal("10.00"),
    }
