from typing import Any


class TypeNotExpected(TypeError):
    def __init__(
        self,
        current_value_name: str,
        current_value: Any,
        expected_type: type
    ) -> None:
        self.current_value = current_value
        self.expected_type = expected_type
        self.current_value_type = type(current_value)
        self.current_value_name = current_value_name
        raise TypeError(
            f"{self.current_value_name!r} with value "
            f"{self.current_value!r} has an unexpected type.\n"
            f"Current type: {self.current_value_type!r}\n"
            f"Expected type: {self.expected_type!r}."
            )
