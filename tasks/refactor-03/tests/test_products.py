from products import find_products


PRODUCTS = [
    {"name": "Notebook Stand", "available": True},
    {"name": "Notebook", "available": False},
    {"name": "Desk Lamp", "available": True},
]


def test_find_products_by_partial_name():
    assert [p["name"] for p in find_products(PRODUCTS, "note")] == [
        "Notebook Stand",
        "Notebook",
    ]
