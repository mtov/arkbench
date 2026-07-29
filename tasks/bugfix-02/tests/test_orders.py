import pytest
from orders import create_order


VALID_CUSTOMER = {"id": 1, "name": "Alice"}
VALID_ITEMS = [{"product_id": 10, "quantity": 2}]


def test_create_valid_order():
    order = create_order(VALID_CUSTOMER, VALID_ITEMS)
    assert order["item_count"] == 2


@pytest.mark.parametrize(
    "customer,items",
    [
        (None, VALID_ITEMS),
        ({}, VALID_ITEMS),
        (VALID_CUSTOMER, None),
        (VALID_CUSTOMER, []),
    ],
)
def test_rejects_missing_customer_or_items(customer, items):
    with pytest.raises(ValueError):
        create_order(customer, items)
