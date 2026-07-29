import ast
from pathlib import Path


ROOT = Path(__file__).parents[1] / "src"


def names_in(filename):
    tree = ast.parse((ROOT / filename).read_text())
    return {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name)
    } | {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    }


def test_old_name_is_removed():
    all_names = names_in("products.py") | names_in("filtering.py")
    assert "find_products_by_name" in all_names
    assert "find_products" not in all_names
