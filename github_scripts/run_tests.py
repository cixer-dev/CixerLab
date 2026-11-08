from pathlib import Path
import subprocess
import sys


def main() -> int:
    """Run pytest against the root-level tests directory."""
    project_root = Path(__file__).resolve().parent.parent
    tests_directory = project_root / "tests"

    if not tests_directory.is_dir():
        print(f"Test directory not found: {tests_directory}", file=sys.stderr)
        return 1

    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(tests_directory)],
        cwd=project_root,
        check=False,
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
