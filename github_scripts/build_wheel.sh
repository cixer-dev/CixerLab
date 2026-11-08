#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if ! command -v poetry >/dev/null 2>&1; then
  echo "Error: Poetry is not installed or is not on PATH." >&2
  exit 1
fi

if [[ ! -f pyproject.toml ]]; then
  echo "Error: pyproject.toml was not found in $SCRIPT_DIR." >&2
  exit 1
fi

poetry build --format wheel --clean

if ! find dist -maxdepth 1 -type f -name '*.whl' -print -quit | grep -q .; then
  echo "Error: Poetry finished without producing a wheel in dist/." >&2
  exit 1
fi

echo "Wheel built successfully."
