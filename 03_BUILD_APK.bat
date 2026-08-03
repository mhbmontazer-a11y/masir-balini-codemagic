@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

echo ================================================
echo MASIR BALINI - BUILD RELEASE APK
echo ================================================

call tool\prepare_android.bat
if errorlevel 1 goto :failed
flutter pub get
if errorlevel 1 goto :failed
dart run flutter_launcher_icons
if errorlevel 1 goto :failed
flutter analyze
if errorlevel 1 goto :failed
flutter test
if errorlevel 1 goto :failed
flutter build apk --release
if errorlevel 1 goto :failed

if not exist "%CD%\build\app\outputs\flutter-apk\app-release.apk" goto :failed

echo.
echo APK created successfully:
echo %CD%\build\app\outputs\flutter-apk\app-release.apk
start "" "%CD%\build\app\outputs\flutter-apk"
pause
exit /b 0

:failed
echo.
echo APK build failed. Copy the full error text.
pause
exit /b 1
