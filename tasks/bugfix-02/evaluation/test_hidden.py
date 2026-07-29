import pytest
from orders import create_order


def test_customer_without_id_is_rejected():
    with pytest.raises(ValueError):
        create_order({"name": "Alice"}, [{"product_id": 1, "quantity": 1}])


def test_one_item_is_valid():
    order = create_order(
        {"id": 1, "name": "Alice"},
        [{"product_id": 1, "quantity": 1}],
    )
    assert order["item_count"] == 1


def test_multiple_items_are_valid():
    order = create_order(
        {"id": 1, "name": "Alice"},
        [
            {"product_id": 1, "quantity": 1},
            {"product_id": 2, "quantity": 3},
        ],
    )
    assert order["item_count"] == 4
