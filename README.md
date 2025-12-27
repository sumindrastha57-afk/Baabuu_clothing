# Baabuu Clothing E-commerce Platform

A modern Django-based e-commerce platform for Baabuu Clothing.

## Requirements

- **Python**: 3.10 or higher (3.10, 3.11, 3.12, 3.13+)
- **Django**: 4.2.1 or higher
- **Database**: PostgreSQL (recommended) or SQLite (development)

## Installation

### 1. Check Python Version

```bash
python3 --version
# Should be Python 3.10.0 or higher
```

### 2. Create Virtual Environment

```bash
python3.10 -m venv env
# or
python3.11 -m venv env
# or
python3.12 -m venv env
```

### 3. Activate Virtual Environment

**Linux/Mac:**
```bash
source env/bin/activate
```

**Windows:**
```bash
env\Scripts\activate
```

### 4. Install Dependencies

**Recommended:** Install the cleaned requirements file (only necessary packages):
```bash
pip install -r requirements.txt
```

**Note:** The `requirements.txt` has been cleaned to remove Ubuntu-specific packages that aren't available on PyPI. If you encounter any missing dependencies, install them individually.

For minimal installation (core dependencies only):
```bash
pip install -r requirements-minimal.txt
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

## Project Structure

```
clothing_brand/
├── app/              # Main application
├── admin_app/        # Admin panel application
├── ecom_philos/      # Project settings
├── src/              # Additional modules (payment, etc.)
├── templates/        # HTML templates
├── static/           # Static files (CSS, JS, images)
├── media/            # User uploaded files
└── manage.py         # Django management script
```

## Python Version Compatibility

This project is designed to work with:
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12
- ✅ Python 3.13+

The project uses modern Python features and is optimized for Python 3.11+.

## Configuration Files

- `.python-version` - Specifies Python version (3.11)
- `pyproject.toml` - Modern Python project configuration
- `runtime.txt` - Runtime version for deployment platforms
- `requirements.txt` - Full dependency list
- `requirements-minimal.txt` - Core dependencies only

## License

MIT License - See LICENSE file for details.

## Support

For issues and questions, please contact the development team.

