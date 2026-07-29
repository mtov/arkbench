def summarize_order(order):
    return {
        "order_id": order["id"],
        "customer_name": order["customer"]["name"],
        "item_count": sum(item["quantity"] for item in order["items"]),
        "total": order["total"],
    }


def export_orders_csv(orders):
    raise NotImplementedError
