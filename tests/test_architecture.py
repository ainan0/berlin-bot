import ast
import sys
from pathlib import Path

import pytest

ALLOWED_IN_DOMAIN = {*sys.stdlib_module_names, "pandas", "numpy"}


def imported_modules(file: Path) -> list[str]:
    """Full names of all modules that a file imports"""
    modules = []
    for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            modules += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    return modules


def is_allowed_in_domain(module: str) -> bool:
    package = module.split(".")[0]
    is_own_domain = package == "berlin_bot" and ".domain." in module
    return is_own_domain or package in ALLOWED_IN_DOMAIN


def test_domain_imports_no_frameworks_and_no_other_layers():
    domain_files = list(Path("src/berlin_bot").glob("*/domain/*.py"))

    forbidden = [
        f"{file}: {module}"
        for file in domain_files
        for module in imported_modules(file)
        if not is_allowed_in_domain(module)
    ]

    assert domain_files
    assert forbidden == []


@pytest.mark.parametrize("folder", ["*/application", "ui"])
def test_only_the_composition_root_imports_infrastructure(folder: str):
    files = list(Path("src/berlin_bot").glob(f"{folder}/*.py"))

    forbidden = [
        f"{file}: {module}"
        for file in files
        for module in imported_modules(file)
        if ".infrastructure" in module
    ]

    assert files
    assert forbidden == []
