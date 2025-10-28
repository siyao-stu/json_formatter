@echo off
echo ========================================
echo    JSON Formatter Tool - Windows Build Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python first.
    pause
    exit /b 1
)

REM Check if PyInstaller is installed
pip list | findstr PyInstaller >nul
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
    if errorlevel 1 (
        echo ERROR: PyInstaller installation failed.
        pause
        exit /b 1
    )
)

echo.
echo Starting JSON Formatter build process...
echo.

REM Clean previous builds
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist

REM Create Windows executable
pyinstaller --onefile --windowed --name "JSONFormatter" --add-data "example.json;." gui_app.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Build Successful!
echo ========================================
echo.
echo Generated executable: dist\JSONFormatter.exe
echo.
echo Usage Instructions:
echo   1. Double-click JSONFormatter.exe to run
echo   2. Input JSON data in the interface
echo   3. Click "Format JSON" button
echo   4. Use other features: Clear, Load from File, Save to File, Copy Result
echo.
echo System Requirements:
echo   - Windows 7 or later
echo   - No additional dependencies required
echo.
pause
