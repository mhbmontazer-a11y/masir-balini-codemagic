@echo off
setlocal EnableExtensions
cd /d "%~dp0\.."

if exist "android\app\src\main\AndroidManifest.xml" (
  echo Android platform files already exist.
  exit /b 0
)

where flutter >nul 2>nul
if errorlevel 1 (
  echo Flutter was not found in PATH.
  exit /b 1
)

set "TEMP_PROJECT=%TEMP%\masir_balini_template_%RANDOM%_%RANDOM%"
if exist "%TEMP_PROJECT%" rmdir /s /q "%TEMP_PROJECT%"

flutter create --no-pub --platforms=android --org ir.masirbalini --project-name masir_balini "%TEMP_PROJECT%"
if errorlevel 1 goto :failed

if exist android rmdir /s /q android
xcopy "%TEMP_PROJECT%\android" "android\" /E /I /H /Y >nul
if errorlevel 1 goto :failed
copy /Y "%TEMP_PROJECT%\.metadata" ".metadata" >nul
if errorlevel 1 goto :failed

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$p='android/app/src/main/AndroidManifest.xml';" ^
  "$t=[IO.File]::ReadAllText($p);" ^
  "$t=$t.Replace('android:label=\"masir_balini\"','android:label=\"مسیر بالینی\"');" ^
  "[IO.File]::WriteAllText($p,$t,(New-Object Text.UTF8Encoding($false)))"
if errorlevel 1 goto :failed

rmdir /s /q "%TEMP_PROJECT%" >nul 2>nul
echo Android platform files were generated successfully.
exit /b 0

:failed
set "RESULT=%ERRORLEVEL%"
if exist "%TEMP_PROJECT%" rmdir /s /q "%TEMP_PROJECT%" >nul 2>nul
if "%RESULT%"=="0" set "RESULT=1"
exit /b %RESULT%
