#!/usr/bin/env bash
set -Eeuo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
project_root="$(cd -- "$script_dir/.." && pwd)"
cd "$project_root"

if ! command -v poetry >/dev/null 2>&1; then
  echo "Error: Poetry is not installed or is not on PATH." >&2
  exit 1
fi

if [[ ! -f pyproject.toml ]]; then
  echo "Error: pyproject.toml was not found in $project_root." >&2
  exit 1
fi

mkdir -p dist
find dist -maxdepth 1 -type f -name '*.whl' -delete

poetry build --format wheel --output "$project_root/dist"

shopt -s nullglob
wheels=(dist/*.whl)

if (( ${#wheels[@]} != 1 )); then
  echo "Error: Expected exactly one wheel in dist; found ${#wheels[@]}." >&2
  exit 1
fi

echo "Built wheel: ${wheels[0]}"
