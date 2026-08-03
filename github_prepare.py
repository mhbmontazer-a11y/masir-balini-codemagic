#!/usr/bin/env python3
"""Normalize a accidentally flattened GitHub upload and validate project layout.

This script is intentionally stored at repository root so GitHub Actions can run it
whether the project was uploaded correctly or all nested files were flattened.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

MOVE_MAP = {
    # Flutter sources
    "main.dart": "lib/main.dart",
    "app_theme.dart": "lib/core/app_theme.dart",
    "persian.dart": "lib/core/persian.dart",
    "app_database.dart": "lib/data/app_database.dart",
    "models.dart": "lib/domain/models.dart",
    "adaptive_review_service.dart": "lib/services/adaptive_review_service.dart",
    "app_controller.dart": "lib/services/app_controller.dart",
    "backup_service.dart": "lib/services/backup_service.dart",
    "excel_export_service.dart": "lib/services/excel_export_service.dart",
    "report_calculator.dart": "lib/services/report_calculator.dart",
    "home_shell.dart": "lib/ui/home_shell.dart",
    # Tests
    "adaptive_review_service_test.dart": "test/adaptive_review_service_test.dart",
    "persian_number_test.dart": "test/persian_number_test.dart",
    "report_calculator_test.dart": "test/report_calculator_test.dart",
    "seed_validation_test.dart": "test/seed_validation_test.dart",
    # Assets
    "app_icon.png": "assets/branding/app_icon.png",
    "app_icon_foreground.png": "assets/branding/app_icon_foreground.png",
    "clinical_psychology_plan_1405_professional_final.xlsx": "assets/seed/clinical_psychology_plan_1405_professional_final.xlsx",
    "normalized_seed_v2.json": "assets/seed/normalized_seed_v2.json",
    "ui_concept_alt.png": "assets/ui/ui_concept_alt.png",
    "ui_reference.png": "assets/ui/ui_reference.png",
    "01_dashboard.png": "assets/ui/screens/01_dashboard.png",
    "02_today_plan.png": "assets/ui/screens/02_today_plan.png",
    "03_study_report.png": "assets/ui/screens/03_study_report.png",
    "04_reviews.png": "assets/ui/screens/04_reviews.png",
    "05_weekly_report.png": "assets/ui/screens/05_weekly_report.png",
    "06_adaptive_review.png": "assets/ui/screens/06_adaptive_review.png",
    "07_charts.png": "assets/ui/screens/07_charts.png",
    "08_settings.png": "assets/ui/screens/08_settings.png",
    "initial_program.masirbackup": "samples/initial_program.masirbackup",
    # Build utilities, in case a browser flattened them as well
    "prepare_android.sh": "tool/prepare_android.sh",
    "prepare_android.bat": "tool/prepare_android.bat",
    "validate_project.py": "tool/validate_project.py",
}

REQUIRED = [
    "pubspec.yaml",
    "lib/main.dart",
    "lib/core/app_theme.dart",
    "lib/core/persian.dart",
    "lib/data/app_database.dart",
    "lib/domain/models.dart",
    "lib/services/adaptive_review_service.dart",
    "lib/services/app_controller.dart",
    "lib/services/backup_service.dart",
    "lib/services/excel_export_service.dart",
    "lib/services/report_calculator.dart",
    "lib/ui/home_shell.dart",
    "assets/branding/app_icon.png",
    "assets/branding/app_icon_foreground.png",
    "assets/seed/normalized_seed_v2.json",
    "assets/seed/clinical_psychology_plan_1405_professional_final.xlsx",
    "tool/prepare_android.sh",
    "tool/validate_project.py",
]


def move_if_needed(source_name: str, destination_name: str) -> bool:
    source = ROOT / source_name
    destination = ROOT / destination_name
    if destination.exists() or not source.exists():
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(destination))
    print(f"Moved {source_name} -> {destination_name}")
    return True


def main() -> int:
    moved = sum(move_if_needed(src, dst) for src, dst in MOVE_MAP.items())
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    if missing:
        print("\nERROR: The repository is incomplete. Missing required files:", file=sys.stderr)
        for name in missing:
            print(f"  - {name}", file=sys.stderr)
        print(
            "\nUpload the extracted project folder with its subfolders intact; "
            "do not upload a ZIP file or a Windows search result.",
            file=sys.stderr,
        )
        return 2
    print(f"Repository layout is valid. Repaired files: {moved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
