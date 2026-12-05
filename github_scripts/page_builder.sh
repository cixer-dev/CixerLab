#!/usr/bin/env bash
set -Eeuo pipefail

repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
site_dir="$repo_root/dist/site"

cd "$repo_root"
poetry run mkdocs build --clean

if [[ ! -s "$site_dir/index.html" ]]; then
  echo "MkDocs did not produce $site_dir/index.html."
  exit 1
fi

echo "MkDocs site built successfully at $site_dir."
