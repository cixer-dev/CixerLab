import argparse
import os
import sys
from pathlib import Path

from github_scripts.project_version_analyzer.pyproject_parser import (
    PyProjectParser,
)


def get_previous_and_current_paths() -> tuple[str, str]:
    """Return the previous and current pyproject.toml paths."""
    argument_parser = argparse.ArgumentParser(
        description=(
            "Read the versions from the previous and current "
            "pyproject.toml files."
        )
    )
    argument_parser.add_argument(
        "previous_pyproject_path",
        help="Path to the previous pyproject.toml file.",
    )
    argument_parser.add_argument(
        "current_pyproject_path",
        help="Path to the current pyproject.toml file.",
    )
    arguments = argument_parser.parse_args()

    return (
        arguments.previous_pyproject_path,
        arguments.current_pyproject_path,
    )


def write_outputs(current_version: str, previous_version: str) -> None:
    """Write version values to GitHub Actions outputs or standard output."""
    output_lines = (
        f"current_version={current_version}",
        f"previous_version={previous_version}",
    )
    output_path = os.environ.get("GITHUB_OUTPUT")

    if output_path:
        with Path(output_path).open("a", encoding="utf-8") as output_file:
            output_file.write("\n".join(output_lines) + "\n")
    else:
        print("\n".join(output_lines))


def main() -> int:
    """Read both project versions and make them available as outputs."""
    previous_path, current_path = get_previous_and_current_paths()

    previous_version = PyProjectParser(previous_path).version
    current_version = PyProjectParser(current_path).version

    write_outputs(
        current_version=current_version,
        previous_version=previous_version,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
