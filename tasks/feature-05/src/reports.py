from decimal import Decimal

from orders import calculate_subtotal
from pricing import format_price


def sales_report(orders):
    total = sum(
        (calculate_subtotal(order["items"]) for order in orders),
        Decimal("0.00"),
    )
    return {
        "order_count": len(orders),
        "total": total,
        "formatted_total": format_price(total),
    }
