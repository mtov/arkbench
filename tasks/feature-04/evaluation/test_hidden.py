from copy import deepcopy
from decimal import Decimal
from reports import group_sales_by_category


def test_no_orders():
    assert group_sales_by_category([]) == {}


def test_same_category_across_orders():
    orders = [
        {
            "items": [
                {
                    "category": "books",
                    "unit_price": Decimal("10.00"),
                    "quantity": 2,
                }
            ]
        },
        {
            "items": [
                {
                    "category": "books",
                    "unit_price": Decimal("5.00"),
                    "quantity": 3,
                }
            ]
        },
    ]
    assert group_sales_by_category(orders) == {
        "books": Decimal("35.00")
    }


def test_input_is_not_modified():
    orders = [
        {
            "items": [
                {
                    "category": "office",
                    "unit_price": Decimal("2.50"),
                    "quantity": 4,
                }
            ]
        }
    ]
    original = deepcopy(orders)
    group_sales_by_category(orders)
    assert orders == original
