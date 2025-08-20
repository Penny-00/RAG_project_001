@echo off
echo Setting up PERMANENT PATH for Poppler and Tesseract...
echo.
echo NOTE: This script must be run as Administrator to modify system PATH
echo.
echo Current directory: %~dp0
echo.

:: Get current directory
set CURRENT_DIR=%~dp0

:: Set paths
set POPPLER_PATH=%CURRENT_DIR%poppler-23.11.0\Library\bin
set TESSERACT_PATH=C:\Program Files\Tesseract-OCR

echo Poppler path: %POPPLER_PATH%
echo Tesseract path: %TESSERACT_PATH%
echo.

:: Check if paths exist
if exist "%POPPLER_PATH%" (
    echo Poppler path exists ✓
) else (
    echo ERROR: Poppler path not found!
    pause
    exit /b 1
)

if exist "%TESSERACT_PATH%" (
    echo Tesseract path exists ✓
) else (
    echo ERROR: Tesseract path not found!
    pause
    exit /b 1
)

echo.
echo Adding to system PATH permanently...
echo.

:: Add to system PATH permanently
setx PATH "%POPPLER_PATH%;%TESSERACT_PATH%;%PATH%"

if %ERRORLEVEL% EQU 0 (
    echo ✓ Successfully added to system PATH!
    echo.
    echo The changes will take effect in new command prompt windows.
    echo You can now run your Streamlit app with full OCR support.
) else (
    echo ✗ Failed to update system PATH. Make sure you're running as Administrator.
)

echo.
echo Testing current session...
echo.

:: Test both tools
echo Testing Poppler...
pdftotext --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✓ Poppler working
) else (
    echo ✗ Poppler not working in current session
)

echo Testing Tesseract...
tesseract --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✓ Tesseract working
) else (
    echo ✗ Tesseract not working in current session
)

echo.
echo Setup complete!
echo.
echo To test OCR functionality:
echo 1. Open a NEW command prompt (PATH changes don't affect current session)
echo 2. Navigate to: %CURRENT_DIR%
echo 3. Run: streamlit run streamlit_app.py
echo 4. Upload a PDF with images/scanned text to test OCR
echo.
pause
