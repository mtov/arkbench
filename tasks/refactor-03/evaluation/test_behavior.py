import products
from filtering import search_available_products


PRODUCTS = [
    {"name": "Notebook Stand", "available": True},
    {"name": "Notebook", "available": False},
    {"name": "Desk Lamp", "available": True},
]


def search_function():
    return getattr(
        products,
        "find_products_by_name",
        getattr(products, "find_products", None),
    )


def test_search_by_full_name():
    assert search_function()(PRODUCTS, "Desk Lamp") == [PRODUCTS[2]]


def test_search_without_results():
    assert search_function()(PRODUCTS, "Mouse") == []


def test_consumer_behavior():
    assert search_available_products(PRODUCTS, "note") == [PRODUCTS[0]]
