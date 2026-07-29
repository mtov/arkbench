import ast
from pathlib import Path


ROOT = Path(__file__).parents[1] / "src"


def parse(name):
    return ast.parse((ROOT / name).read_text())


def function_names(tree):
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


def called_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            names.add(node.func.id)
    return names


def test_calculate_subtotal_is_extracted_and_used():
    pricing = parse("pricing.py")
    orders = parse("orders.py")
    reports = parse("reports.py")

    assert "calculate_subtotal" in function_names(pricing)
    assert "calculate_subtotal" in called_names(orders)
    assert "calculate_subtotal" in called_names(reports)
