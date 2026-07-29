import ast
from pathlib import Path


ROOT = Path(__file__).parents[1] / "src"


def function_names(filename):
    tree = ast.parse((ROOT / filename).read_text())
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


def test_function_moved_to_formatting_module():
    assert "format_price" in function_names("formatting.py")
    assert "format_price" not in function_names("pricing.py")


def test_reports_imports_from_formatting():
    tree = ast.parse((ROOT / "reports.py").read_text())
    imports = {
        (node.module, alias.name)
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    assert ("formatting", "format_price") in imports
    assert ("pricing", "format_price") not in imports
