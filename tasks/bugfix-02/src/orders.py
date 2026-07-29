from validators import validate_order


def create_order(customer, items):
    validate_order(customer, items)
    return {
        "customer": customer,
        "items": items,
        "item_count": sum(item["quantity"] for item in items),
    }
