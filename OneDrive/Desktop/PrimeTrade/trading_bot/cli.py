"""
CLI entry point module - allows running as module
"""

import sys
import os

# Add parent directory to path to allow imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cli import main

if __name__ == "__main__":
    main()
