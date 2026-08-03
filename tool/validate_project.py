#!/usr/bin/env python3
"""Validate bundled project data using only Python's standard library."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> None:
    raise AssertionError(message)


def require_file(relative: str) -> Path:
    path = ROOT / relative
    if not path.is_file() or path.stat().st_size == 0:
        fail(f"Missing or empty file: {relative}")
    return path


def validate_seed() -> None:
    seed_path = require_file('assets/seed/normalized_seed_v2.json')
    source_path = require_file(
        'assets/seed/clinical_psychology_plan_1405_professional_final.xlsx'
    )
    seed = json.loads(seed_path.read_text(encoding='utf-8'))

    days = seed.get('planDays')
    units = seed.get('studyUnits')
    weeks = seed.get('weeklyReports')
    subjects = seed.get('subjects')
    if not isinstance(days, list) or len(days) != 81:
        fail('The seed must contain exactly 81 plan days.')
    if not isinstance(units, list) or len(units) != 180:
        fail('The seed must contain exactly 180 study units.')
    if not isinstance(weeks, list) or len(weeks) != 12:
        fail('The seed must contain exactly 12 weekly reports.')
    if not isinstance(subjects, list) or len(subjects) != 3:
        fail('The seed must contain exactly 3 subjects.')

    expected_totals = {
        'totalMinutes': 19440,
        'totalNewPages': 2075,
        'totalTests': 1377,
    }
    for key, expected in expected_totals.items():
        actual = sum(int(day.get(key, 0)) for day in days)
        if actual != expected:
            fail(f'Unexpected {key}: expected {expected}, got {actual}.')

    unit_codes = [unit.get('unitCode') for unit in units]
    if unit_codes[0] != 'U001' or unit_codes[-1] != 'U180':
        fail('Study unit range must be U001 through U180.')
    if len(set(unit_codes)) != 180:
        fail('Study unit codes must be unique.')

    digest = hashlib.sha256(source_path.read_bytes()).hexdigest()
    if seed.get('sourceSha256') != digest:
        fail('The source workbook SHA-256 does not match the seed metadata.')


def validate_workbook() -> None:
    workbook = require_file(
        'assets/seed/clinical_psychology_plan_1405_professional_final.xlsx'
    )
    expected = [
        'داشبورد',
        'برنامه خرد',
        'مرور تطبیقی',
        'ممیزی و فرضیات',
        'گزارش روزانه',
        'گزارش هفتگی',
    ]
    with zipfile.ZipFile(workbook) as archive:
        bad_file = archive.testzip()
        if bad_file is not None:
            fail(f'Corrupt workbook member: {bad_file}')
        xml = archive.read('xl/workbook.xml')
    root = ET.fromstring(xml)
    namespace = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    names = [sheet.attrib['name'] for sheet in root.findall('.//m:sheet', namespace)]
    if names != expected:
        fail(f'Unexpected workbook sheets: {names!r}')


def validate_png(relative: str, expected_size: tuple[int, int] | None = None) -> None:
    path = require_file(relative)
    header = path.read_bytes()[:24]
    if len(header) != 24 or header[:8] != b'\x89PNG\r\n\x1a\n':
        fail(f'Invalid PNG file: {relative}')
    width, height = struct.unpack('>II', header[16:24])
    if width <= 0 or height <= 0:
        fail(f'Invalid PNG dimensions: {relative}')
    if expected_size is not None and (width, height) != expected_size:
        fail(
            f'Unexpected PNG size for {relative}: '
            f'expected {expected_size}, got {(width, height)}.'
        )


def validate_backup() -> None:
    backup = require_file('samples/initial_program.masirbackup')
    if backup.read_bytes()[:16] != b'SQLite format 3\x00':
        fail('The sample backup is not an SQLite database.')

    required_tables = {
        'metadata',
        'subjects',
        'plan_days',
        'plan_parts',
        'daily_reports',
        'study_units',
        'review_states',
        'review_events',
        'weekly_notes',
        'audit_logs',
        'export_history',
    }
    uri = f'file:{backup.as_posix()}?mode=ro'
    with sqlite3.connect(uri, uri=True) as connection:
        result = connection.execute('PRAGMA integrity_check').fetchone()
        if result != ('ok',):
            fail(f'Sample backup integrity check failed: {result!r}')
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        missing = sorted(required_tables - tables)
        if missing:
            fail(f'Sample backup is missing tables: {missing!r}')
        expected_counts = {
            'subjects': 3,
            'plan_days': 81,
            'plan_parts': 162,
            'daily_reports': 81,
            'study_units': 180,
            'review_states': 180,
            'weekly_notes': 12,
        }
        for table, expected in expected_counts.items():
            actual = connection.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
            if actual != expected:
                fail(f'Unexpected row count for {table}: {actual}.')


def validate_pubspec_assets() -> None:
    pubspec = require_file('pubspec.yaml').read_text(encoding='utf-8')
    required_assets = [
        'assets/seed/normalized_seed_v2.json',
        'assets/seed/clinical_psychology_plan_1405_professional_final.xlsx',
        'assets/branding/app_icon.png',
        'assets/branding/app_icon_foreground.png',
        'assets/ui/ui_reference.png',
        'assets/ui/ui_concept_alt.png',
    ]
    for asset in required_assets:
        require_file(asset)
        if f'- {asset}' not in pubspec:
            fail(f'Asset is not declared in pubspec.yaml: {asset}')


def main() -> int:
    try:
        validate_seed()
        validate_workbook()
        validate_backup()
        validate_pubspec_assets()
        validate_png('assets/branding/app_icon.png', (1024, 1024))
        validate_png('assets/branding/app_icon_foreground.png', (1024, 1024))
        validate_png('assets/ui/ui_reference.png')
        validate_png('assets/ui/ui_concept_alt.png')
    except (AssertionError, OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print(f'VALIDATION FAILED: {error}', file=sys.stderr)
        return 1
    print('Project data validation passed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
