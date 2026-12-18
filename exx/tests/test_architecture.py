import ast
from pathlib import Path

DOMAIN_DIR = Path(__file__).resolve().parent.parent / "domain"
FORBIDDEN_PREFIXES = ("adapters", "tkinter", "requests", "urllib", "sqlite3")


def test_domain_does_not_import_adapters_or_external_libs() -> None:
    violations: list[str] = []

    for py_file in DOMAIN_DIR.rglob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.startswith(FORBIDDEN_PREFIXES):
                        violations.append(f"{py_file.name}: import {alias.name}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module.startswith(FORBIDDEN_PREFIXES):
                    violations.append(f"{py_file.name}: from {node.module} import ...")

    assert not violations, "Порушено межі ядра:\n" + "\n".join(violations)
