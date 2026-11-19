from typing import Any


class TypeNotExpected(TypeError):
    def __init__(
        self,
        current_value_name: str,
        current_value: Any,
        expected_type: type
    ) -> None:
        """Raise a TypeError describing a value with an unexpected type.

        :param current_value_name: The name associated with the current value.
        :param current_value: The value whose type is unexpected.
        :param expected_type: The type expected for the value.
        """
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
