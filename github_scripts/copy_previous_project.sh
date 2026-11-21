#!/usr/bin/env bash
set -Eeuo pipefail

if [[ "$#" -ne 2 ]]; then
  echo "Usage: $0 <previous_git_path> <destination_pyproject_path>" >&2
  exit 1
fi

previous_git_path="$1"
destination_pyproject_path="$2"
workspace="${GITHUB_WORKSPACE:-$PWD}"
current_pyproject_path="$workspace/pyproject.toml"

if [[ ! -f "$current_pyproject_path" ]]; then
  echo "The current commit does not contain pyproject.toml." >&2
  exit 1
fi

if ! git -C "$workspace" rev-parse HEAD^ >/dev/null 2>&1; then
  echo "There is no previous commit to compare." >&2
  exit 1
fi

if ! git -C "$workspace" cat-file -e "$previous_git_path" 2>/dev/null; then
  echo "The previous commit does not contain pyproject.toml." >&2
  exit 1
fi

destination_directory="$(dirname "$destination_pyproject_path")"

if ! mkdir -p "$destination_directory"; then
  echo "Could not create destination directory: $destination_directory" >&2
  exit 1
fi

temporary_file="$(mktemp "$destination_directory/.previous-pyproject.XXXXXX")"
trap 'rm -f "$temporary_file"' EXIT

if ! git -C "$workspace" show "$previous_git_path" > "$temporary_file"; then
  echo "Could not read pyproject.toml from the previous commit." >&2
  exit 1
fi

if ! cp -- "$temporary_file" "$destination_pyproject_path"; then
  echo "Could not copy the previous pyproject.toml." >&2
  exit 1
fi

if ! cmp -s -- "$temporary_file" "$destination_pyproject_path"; then
  echo "The copied file does not match the previous pyproject.toml." >&2
  exit 1
fi

exit 0
