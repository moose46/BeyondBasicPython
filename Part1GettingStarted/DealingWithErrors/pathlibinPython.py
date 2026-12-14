import os
from pathlib import Path

print(Path('spam') / 'Bacon' / 'eggs')  # spam/Bacon/eggs
print(f"Windows path: {Path('spam') / 'Bacon' / 'eggs'}")  # Windows path
print(f"Current working directory: {Path.cwd()}")  # Current working directory
print(f"Home directory: {Path.home()}")  # Home directory
os.chdir(Path.home())  # Change current working directory to home directory
os.chdir("/moose")  # Change current working directory to non existant directory
"""
command line to check python version
    python -c "import sys;print(sys.version)"
"""
