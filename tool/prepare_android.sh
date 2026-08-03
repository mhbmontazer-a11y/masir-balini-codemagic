#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ -f android/app/src/main/AndroidManifest.xml ]]; then
  echo "Android platform files already exist."
  exit 0
fi

if ! command -v flutter >/dev/null 2>&1; then
  echo "Flutter was not found in PATH." >&2
  exit 1
fi

TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

flutter create \
  --no-pub \
  --platforms=android \
  --org ir.masirbalini \
  --project-name masir_balini \
  "$TEMP_DIR/template"

rm -rf android
cp -R "$TEMP_DIR/template/android" ./android
cp "$TEMP_DIR/template/.metadata" ./.metadata

python3 - <<'PY'
from pathlib import Path
manifest = Path('android/app/src/main/AndroidManifest.xml')
text = manifest.read_text(encoding='utf-8')
text = text.replace('android:label="masir_balini"', 'android:label="مسیر بالینی"')
manifest.write_text(text, encoding='utf-8')
PY

echo "Android platform files were generated successfully."
