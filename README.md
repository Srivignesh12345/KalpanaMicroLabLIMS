# LIMS Core - Kalpana Micro Lab LIMS

**Desktop Laboratory Information Management System**

A production-grade Windows desktop application for managing complete diagnostic laboratory workflows: Patient → Visit → Tests → Billing → Sample → Laboratory → Results → Verification → Report → Delivery.

## Version

**Current Version:** 1.0.0 (Phase 1 - Foundation)

## Technology Stack

- **Python:** 3.13+
- **GUI Framework:** PySide6 (Qt)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0+
- **Migrations:** Alembic
- **Configuration:** Pydantic Settings
- **Logging:** Structlog
- **PDF Generation:** ReportLab, WeasyPrint
- **Testing:** Pytest, Pytest-Qt
- **Code Quality:** Black, Ruff, MyPy
- **Packaging:** PyInstaller

## Project Structure

```
kalpana-micro-lab-lims/
├── app/
│   ├── config/           # Configuration management
│   ├── core/             # Core functionality (logging, etc.)
│   ├── database/         # Database connection and session management
│   ├── models/           # SQLAlchemy database models
│   ├── repositories/     # Data access layer
│   ├── services/         # Business logic services
│   ├── domain/           # Domain models and business rules
│   ├── modules/          # Feature modules
│   │   ├── authentication/
│   │   ├── patients/
│   │   ├── doctors/
│   │   ├── tests/
│   │   ├── packages/
│   │   ├── billing/
│   │   ├── samples/
│   │   ├── laboratory/
│   │   ├── reports/
│   │   ├── inventory/
│   │   ├── notifications/
│   │   └── analytics/
│   ├── ui/               # User interface
│   │   ├── windows/      # Main application windows
│   │   ├── dialogs/      # Dialog windows
│   │   ├── widgets/      # Reusable UI components
│   │   ├── layouts/      # Custom layout managers
│   │   └── resources/    # Images, icons, etc.
│   └── utils/            # Utility functions
├── migrations/           # Alembic database migrations
├── tests/               # Test suite
├── templates/           # Report templates
├── reports/             # Generated reports
├── assets/              # Static assets
├── docs/                # Documentation
├── deployment/          # Deployment scripts
├── .env.example         # Environment configuration template
├── alembic.ini          # Alembic configuration
├── pyproject.toml       # Project configuration
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Features (Phase 1 - Foundation)

- ✅ Repository structure and Python environment
- ✅ PySide6 setup and Qt integration
- ✅ PostgreSQL configuration and SQLAlchemy setup
- ✅ Alembic migration system
- ✅ Configuration system with Pydantic
- ✅ Structured logging with Structlog
- ✅ Application entry point and main window
- ✅ White/green medical design system
- ✅ Sidebar navigation
- ✅ Dashboard placeholder
- ✅ Reusable UI components (buttons, labels, cards)
- ✅ Test framework with Pytest
- ✅ Error handling foundation

## Planned Features (Future Phases)

- Patient management and duplicate detection
- Doctor/referral management
- Test catalogue and categories
- Package/profile system
- Billing and invoicing
- Sample collection and tracking
- Laboratory workflow and results entry
- Report generation and management
- Inventory management
- Analytics and reporting
- Notifications system
- User management and role-based permissions
- WhatsApp report sharing
- Email integration
- Backup and restore

## Installation

### Prerequisites

- Python 3.13 or higher
- PostgreSQL 12 or higher
- Windows 10 or higher (for deployment)

### Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd kalpana-micro-lab-lims
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   copy .env.example .env
   ```
   Edit `.env` with your configuration:
   - Database connection details
   - Security settings
   - Logging configuration
   - Report directories
   - Backup settings

5. **Initialize database**
   ```bash
   # Create database
   createdb kalpana_lims
   
   # Run migrations
   alembic upgrade head
   ```

6. **Run application**
   ```bash
   python app.py
   # or
   python -m app.main
   ```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_config.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Format code with Black
black app/ tests/

# Lint with Ruff
ruff check app/ tests/

# Type check with MyPy
mypy app/
```

### Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# View migration history
alembic history
```

### Adding New Features

1. Create module in `app/modules/`
2. Add models in `app/models/`
3. Create repository in `app/repositories/`
4. Implement service in `app/services/`
5. Build UI components in `app/ui/`
6. Add tests in `tests/`
7. Run tests and code quality checks
8. Commit changes

## Configuration

### Environment Variables

Key environment variables (see `.env.example`):

- `APP_NAME`, `APP_VERSION`, `APP_ENV`, `DEBUG`
- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`
- `SECRET_KEY`, `JWT_SECRET_KEY`
- `LOG_LEVEL`, `LOG_FILE_PATH`
- `REPORT_OUTPUT_DIR`, `REPORT_TEMPLATE_DIR`
- `BACKUP_DIR`, `BACKUP_RETENTION_DAYS`
- `WHATSAPP_ENABLED`, `WHATSAPP_API_KEY`
- `EMAIL_ENABLED`, `EMAIL_SMTP_HOST`

### Database Configuration

Edit `alembic.ini` or use environment variables to configure database connection.

## Building Windows Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --windowed --name "LIMS Core" --icon=assets/icon.ico app/main.py

# The executable will be in dist/
```

## Architecture

### Clean Architecture Principles

```
UI Layer (PySide6)
    ↓
Application Services
    ↓
Domain Logic
    ↓
Repositories (Data Access)
    ↓
SQLAlchemy ORM
    ↓
PostgreSQL Database
```

### Design System

The application uses a clean medical white-and-green theme:

- **Primary Color:** #16A34A (Medical Green)
- **Background:** #FFFFFF (White)
- **Surface:** #F8FAFC (Light Gray)
- **Text:** #1F2937 (Dark Gray)
- **Success:** #16A34A
- **Warning:** #F59E0B
- **Danger:** #DC2626

### Module Organization

Each feature module follows this structure:

```
module_name/
├── __init__.py
├── models.py          # Database models
├── repository.py      # Data access
├── service.py         # Business logic
├── ui/
│   ├── __init__.py
│   ├── widgets.py     # Module-specific widgets
│   └── dialogs.py     # Module-specific dialogs
└── tests/
    ├── __init__.py
    └── test_module.py
```

## Logging

Logs are structured using Structlog and written to:

- **Console:** stdout/stderr
- **File:** `logs/app.log` (rotating)

Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL

## Security

- Password hashing (planned)
- Role-based permissions (planned)
- Session management (planned)
- Secure database credentials
- Input validation
- Audit logging
- Report access control

## Testing

Test coverage includes:

- Unit tests
- Repository tests
- Service tests
- Database tests
- UI tests (where practical)
- Integration tests
- Configuration tests

## Contributing

1. Follow the existing code style
2. Write tests for new features
3. Update documentation
4. Run tests before committing
5. Use meaningful commit messages

## License

Proprietary - Kalpana Micro Lab

## Support

For support, contact: info@kalpanamicrolab.com

## Acknowledgments

- Kalpana Micro Lab for the requirements and specification
- PySide6/Qt community for the excellent GUI framework
- SQLAlchemy team for the robust ORM
- Python community for the amazing ecosystem

---

**Note:** This is Phase 1 of the LIMS Core development. Future phases will implement the complete laboratory workflow including patient management, billing, laboratory operations, reporting, and more.
