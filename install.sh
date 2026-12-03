#!/usr/bin/env bash
set -euo pipefail

# Bei jeder veröffentlichten Änderung am installierten Kit erhöhen (MAJOR.MINOR.PATCH).
KIT_VERSION="1.0.0"
SOURCE_DIR="$(cd -- "$(dirname -- "$0")" && pwd)"

if [[ $# -ne 1 ]]; then
  printf 'Verwendung: bash %s /pfad/zum/projekt\n' "$0" >&2
  exit 2
fi

exec python3 "$SOURCE_DIR/kit_installer.py" "$KIT_VERSION" "$SOURCE_DIR" "$1"
