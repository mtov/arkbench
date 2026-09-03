from decimal import Decimal

from reports import sales_report


def test_sales_report_preserves_existing_output_shape():
    orders = [
        {
            "items": [
                {"price": Decimal("10.00"), "quantity": 2},
                {"price": Decimal("2.50"), "quantity": 1},
            ]
        }
    ]

    assert sales_report(orders) == {
        "order_count": 1,
        "total": Decimal("22.50"),
        "formatted_total": "$22.50",
    }
