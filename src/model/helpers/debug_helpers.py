from typing import Any


def print_attributes(
    names_to_values: dict[str, Any],
) -> None:
    """Print multiple named attributes and their values.

    :param names_to_values: A map where each key is
    the name associated with the value.
    """
    for name, value in names_to_values.items():
        print_attribute(name, value)


def print_attribute(name: str, value: Any) -> None:
    """Print an attribute name, value, and type.

    :param name: The attribute name.
    :param value: The attribute value.
    """
    formatted_value_type = type(value).__name__
    print(
            f"[DEBUG] {name}:\n"
            f"{value}\n"
            f"Type: {formatted_value_type}\n"
        )
