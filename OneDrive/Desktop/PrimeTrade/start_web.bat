@echo off
REM PrimeTrade Web Dashboard Startup Script for Windows

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo PrimeTrade Web Dashboard
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Error: Virtual environment not found!
    echo Please run: python -m venv .venv
    echo Then activate it before running this script.
    pause
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if Flask is installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Installing Flask...
    pip install Flask==3.0.0 Flask-CORS==4.0.0
)

REM Check API credentials
echo.
echo Checking API Credentials...
if "%BINANCE_API_KEY%"=="" (
    echo WARNING: BINANCE_API_KEY not set in environment variables
    echo You can configure this through the Settings page.
) else (
    echo OK: BINANCE_API_KEY is set
)

REM Start the web app
echo.
echo ============================================================
echo Starting PrimeTrade Web Dashboard
echo ============================================================
echo.
echo Dashboard available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop
echo ============================================================
echo.

python web_app.py

pause
