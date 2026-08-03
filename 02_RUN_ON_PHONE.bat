@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

echo ================================================
echo MASIR BALINI - RUN ON ANDROID PHONE
echo Make sure USB Debugging is enabled and the phone is connected.
echo ================================================

call tool\prepare_android.bat
if errorlevel 1 goto :failed

flutter devices
if errorlevel 1 goto :failed

echo.
flutter run
if errorlevel 1 goto :failed
exit /b 0

:failed
echo.
echo The app could not run. Copy the full error text.
pause
exit /b 1
