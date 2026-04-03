"""
Startup script for PrimeTrade Web Dashboard
Activates venv and starts the Flask app
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Start the web dashboard"""
    
    # Project root
    project_root = Path(__file__).parent
    venv_path = project_root / '.venv'
    
    print("=" * 60)
    print("PrimeTrade Web Dashboard Startup")
    print("=" * 60)
    
    # Check if venv exists
    if not venv_path.exists():
        print("\n❌ Virtual environment not found!")
        print("Please run: python -m venv .venv")
        print("Then activate it before running this script")
        sys.exit(1)
    
    # Check if web_app.py exists
    web_app_path = project_root / 'web_app.py'
    if not web_app_path.exists():
        print(f"\n❌ web_app.py not found at {web_app_path}")
        sys.exit(1)
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    try:
        import flask
        import flask_cors
        print("✓ Flask and Flask-CORS installed")
    except ImportError as e:
        print(f"\n❌ Missing dependency: {e}")
        print("Installing Flask...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Flask==3.0.0", "Flask-CORS==4.0.0"])
    
    # Check for API credentials
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    print("\n🔐 API Credentials Status")
    if api_key and api_secret:
        print("✓ API credentials found in environment variables")
    else:
        print("⚠️  API credentials not set in environment variables")
        print("   You can set them through the Settings page after starting")
    
    # Start the app
    print("\n🚀 Starting PrimeTrade Web Dashboard...")
    print("\n" + "=" * 60)
    print("Dashboard available at: http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60 + "\n")
    
    try:
        subprocess.call([sys.executable, str(web_app_path)])
    except KeyboardInterrupt:
        print("\n\n⛔ Shutting down...")
        sys.exit(0)

if __name__ == "__main__":
    main()
