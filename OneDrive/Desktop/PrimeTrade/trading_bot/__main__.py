"""
Trading bot module entry point
"""

import sys
import os

# Add parent directory to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cli import main

if __name__ == "__main__":
    sys.exit(main())
