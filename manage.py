#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def check_python_version():
    """Check if Python version is 3.10 or higher."""
    if sys.version_info < (3, 10):
        print("Error: This project requires Python 3.10 or higher.")
        print(f"Current Python version: {sys.version}")
        print("Please upgrade your Python version.")
        sys.exit(1)


def main():
    """Run administrative tasks."""
    # Check Python version before proceeding
    check_python_version()
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecom_philos.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
