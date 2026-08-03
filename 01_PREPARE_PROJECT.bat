@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

echo ================================================
echo MASIR BALINI - PREPARE PROJECT
echo ================================================

where flutter >nul 2>nul
if errorlevel 1 (
  echo Flutter was not found. Install Flutter and add flutter\bin to PATH.
  pause
  exit /b 1
)

where git >nul 2>nul
if errorlevel 1 (
  echo Git was not found. Install Git for Windows first.
  pause
  exit /b 1
)

echo [1/7] Checking Flutter...
flutter doctor -v
echo Flutter doctor output is shown above; Android build checks continue below.

echo [2/7] Creating Android platform files safely...
call tool\prepare_android.bat
if errorlevel 1 goto :failed

echo [3/7] Validating bundled data...
where python >nul 2>nul
if not errorlevel 1 (
  python tool\validate_project.py
  if errorlevel 1 goto :failed
) else (
  echo Python was not found; bundled-data validation was skipped.
)

echo [4/7] Downloading Flutter packages...
flutter pub get
if errorlevel 1 goto :failed

echo [5/7] Creating launcher icons...
dart run flutter_launcher_icons
if errorlevel 1 goto :failed

echo [6/7] Running code analysis...
flutter analyze
if errorlevel 1 goto :analysis_failed

echo [7/7] Running tests...
flutter test
if errorlevel 1 goto :failed

echo.
echo Project preparation finished successfully.
echo Next: connect your Android phone and run 02_RUN_ON_PHONE.bat
pause
exit /b 0

:analysis_failed
echo.
echo Flutter found code issues. Copy the full error text and fix it before building.
pause
exit /b 1

:failed
echo.
echo Preparation failed. Copy the full error text from this window.
pause
exit /b 1
