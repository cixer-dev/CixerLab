from typing import Any


def print_attributes(names: tuple[str, ...], values: tuple[Any, ...]):
    for name, value in zip(names, values):
        print_attribute(name, value)


def print_attribute(name: str, value: Any):
    print(f"[DEBUG] {name}:\n{value}.\nIt has type {type(value)}\n")
