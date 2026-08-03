#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

bash tool/prepare_android.sh
python3 tool/validate_project.py
flutter pub get
dart run flutter_launcher_icons
flutter analyze
flutter test
flutter build apk --release

echo "APK: $(pwd)/build/app/outputs/flutter-apk/app-release.apk"
