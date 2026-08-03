@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

call tool\prepare_android.bat
if errorlevel 1 goto :failed
flutter clean
if errorlevel 1 goto :failed
flutter pub get
if errorlevel 1 goto :failed
dart run flutter_launcher_icons
if errorlevel 1 goto :failed
flutter analyze
if errorlevel 1 goto :failed
flutter test
if errorlevel 1 goto :failed

echo Clean and validation completed successfully.
pause
exit /b 0

:failed
echo Clean and retry failed. Copy the full error text.
pause
exit /b 1
