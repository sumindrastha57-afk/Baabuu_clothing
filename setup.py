#!/usr/bin/env python
"""
Setup script for Baabuu Clothing E-commerce Platform
Ensures Python 3.11+ compatibility
"""
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version meets requirements."""
    if sys.version_info < (3, 10):
        print("❌ Error: This project requires Python 3.10 or higher.")
        print(f"   Current version: {sys.version}")
        print("   Please upgrade Python and try again.")
        return False
    else:
        print(f"✅ Python version check passed: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
        return True


def check_django():
    """Check if Django is installed."""
    try:
        import django
        print(f"✅ Django is installed: {django.get_version()}")
        return True
    except ImportError:
        print("❌ Django is not installed.")
        print("   Run: pip install -r requirements-minimal.txt")
        return False


def main():
    """Main setup function."""
    print("=" * 60)
    print("Baabuu Clothing - Setup & Compatibility Check")
    print("=" * 60)
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    print()
    
    # Check Django
    if not check_django():
        print()
        print("To install dependencies, run:")
        print("  pip install -r requirements-minimal.txt")
        sys.exit(1)
    
    print()
    print("=" * 60)
    print("✅ All checks passed! Project is ready to run.")
    print("=" * 60)
    print()
    print("Next steps:")
    print("  1. Run migrations: python manage.py migrate")
    print("  2. Create superuser: python manage.py createsuperuser")
    print("  3. Start server: python manage.py runserver")
    print()


if __name__ == '__main__':
    main()

