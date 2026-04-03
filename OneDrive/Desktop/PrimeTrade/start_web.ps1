# PrimeTrade Web Dashboard Startup Script for PowerShell

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "PrimeTrade Web Dashboard" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if venv exists
if (-not (Test-Path ".venv")) {
    Write-Host "❌ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run: python -m venv .venv" -ForegroundColor Yellow
    Write-Host "Then: .\.venv\Scripts\Activate.ps1" -ForegroundColor Yellow
    exit 1
}

# Activate virtual environment
Write-Host "🔄 Activating virtual environment..." -ForegroundColor Green
& .\.venv\Scripts\Activate.ps1

# Check Flask installation
Write-Host "📦 Checking dependencies..." -ForegroundColor Green
python -c "import flask" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing Flask and Flask-CORS..." -ForegroundColor Yellow
    pip install Flask==3.0.0 Flask-CORS==4.0.0
}

# Check API credentials
Write-Host ""
Write-Host "🔐 API Credentials Status" -ForegroundColor Green
if ($env:BINANCE_API_KEY -and $env:BINANCE_API_SECRET) {
    Write-Host "✓ API credentials found in environment variables" -ForegroundColor Green
} else {
    Write-Host "⚠️  API credentials not set in environment variables" -ForegroundColor Yellow
    Write-Host "   You can set them through the Settings page after starting" -ForegroundColor Yellow
}

# Start the app
Write-Host ""
Write-Host "🚀 Starting PrimeTrade Web Dashboard..." -ForegroundColor Green
Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Dashboard available at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

python web_app.py
