# Development Guide - LIMS Core

This guide provides detailed information for developers working on the LIMS Core project.

## Getting Started

### Prerequisites

- Python 3.13+
- PostgreSQL 12+
- Git
- Windows 10+ (for deployment target)

### Initial Setup

1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd kalpana-micro-lab-lims
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   copy .env.example .env
   # Edit .env with your settings
   ```

3. **Setup Database**
   ```bash
   createdb kalpana_lims
   alembic upgrade head
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

## Project Architecture

### Layered Architecture

```
┌─────────────────────────────────────┐
│         UI Layer (PySide6)          │
│  Windows, Dialogs, Widgets          │
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│      Application Services           │
│  Business logic, orchestration      │
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│         Domain Logic                │
│  Business rules, validation         │
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│        Repositories                 │
│  Data access, CRUD operations       │
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│         SQLAlchemy ORM              │
│  Database abstraction               │
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│        PostgreSQL Database          │
└─────────────────────────────────────┘
```

### Key Principles

1. **Separation of Concerns:** Each layer has a single responsibility
2. **Dependency Injection:** Dependencies are injected, not hardcoded
3. **Repository Pattern:** Data access through repositories
4. **Service Layer:** Business logic in services
5. **UI Independence:** UI can be replaced without affecting business logic

## Code Organization

### Models (`app/models/`)

Database models using SQLAlchemy:

```python
from app.models.base import BaseModel
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

class Patient(BaseModel):
    __tablename__ = "patients"
    
    name: Mapped[str] = mapped_column(String(255))
    mobile: Mapped[str] = mapped_column(String(20))
```

### Repositories (`app/repositories/`)

Data access layer:

```python
from app.repositories.base import BaseRepository
from app.models.patient import Patient

class PatientRepository(BaseRepository[Patient]):
    def __init__(self, session: Session):
        super().__init__(Patient, session)
    
    def find_by_mobile(self, mobile: str) -> Patient | None:
        # Custom query logic
        pass
```

### Services (`app/services/`)

Business logic layer:

```python
from app.core.logging_config import LoggerMixin

class PatientService(LoggerMixin):
    def __init__(self, patient_repo: PatientRepository):
        self.patient_repo = patient_repo
    
    def create_patient(self, data: dict) -> Patient:
        # Business logic and validation
        pass
```

### UI Components (`app/ui/`)

PySide6 components:

```python
from PySide6.QtWidgets import QWidget
from app.ui.theme import Colors

class CustomWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
```

## Development Workflow

### Adding a New Feature

1. **Create Models**
   - Define database schema in `app/models/`
   - Add relationships and constraints
   - Create migration: `alembic revision --autogenerate -m "description"`

2. **Create Repository**
   - Implement data access in `app/repositories/`
   - Add custom queries if needed
   - Write repository tests

3. **Create Service**
   - Implement business logic in `app/services/`
   - Add validation and error handling
   - Write service tests

4. **Create UI Components**
   - Build widgets in `app/ui/widgets/`
   - Create windows/dialogs in `app/ui/windows/` or `app/ui/dialogs/`
   - Apply theme consistently

5. **Integrate**
   - Connect UI to services
   - Handle user interactions
   - Update state management

6. **Test**
   - Write unit tests
   - Write integration tests
   - Test UI interactions
   - Verify edge cases

7. **Document**
   - Update README if needed
   - Add code comments
   - Update API documentation

### Git Workflow

1. Create feature branch: `git checkout -b feature/feature-name`
2. Make changes and commit: `git commit -m "Add feature"`
3. Run tests: `pytest`
4. Run code quality: `black . && ruff check . && mypy app/`
5. Push and create PR

## Testing

### Test Structure

```
tests/
├── conftest.py           # Pytest fixtures
├── test_config.py        # Configuration tests
├── test_database.py      # Database tests
├── test_models.py        # Model tests
├── test_repositories.py  # Repository tests
├── test_services.py      # Service tests
└── test_ui.py           # UI tests
```

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=app --cov-report=html

# Specific file
pytest tests/test_config.py

# Specific test
pytest tests/test_config.py::test_settings_initialization

# With verbose output
pytest -v
```

### Writing Tests

```python
def test_feature():
    # Arrange
    setup_data()
    
    # Act
    result = perform_action()
    
    # Assert
    assert result == expected
```

## Database Migrations

### Creating Migrations

```bash
# Auto-generate from model changes
alembic revision --autogenerate -m "Add patients table"

# Manual migration
alembic revision -m "Custom migration"
```

### Applying Migrations

```bash
# Upgrade to latest
alembic upgrade head

# Upgrade to specific version
alembic upgrade +1

# Downgrade
alembic downgrade -1

# View history
alembic history

# View current version
alembic current
```

### Migration Best Practices

1. Always review auto-generated migrations
2. Use descriptive migration messages
3. Test migrations in development first
4. Never modify committed migrations
5. Use data migrations for data changes

## UI Development

### Theme System

The application uses a centralized theme system:

```python
from app.ui.theme import Colors, Theme

# Get color
color = Colors.get_color('PRIMARY')

# Apply theme
theme = Theme()
theme.apply_theme(app)
app.setStyleSheet(theme.get_stylesheet())
```

### Custom Widgets

Create reusable widgets in `app/ui/widgets/`:

```python
from app.ui.theme import Colors
from PySide6.QtWidgets import QPushButton

class CustomButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_INVERTED};
            }}
        """)
```

### Layout Guidelines

- Use layouts (QVBoxLayout, QHBoxLayout) instead of fixed positioning
- Set appropriate margins and spacing
- Ensure widgets resize properly
- Test at different window sizes

## Configuration

### Environment Variables

Configuration is managed through `.env` file:

```bash
# Application
APP_NAME=LIMS Core
APP_VERSION=1.0.0
APP_ENV=development
DEBUG=true

# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=kalpana_lims
DB_USER=postgres
DB_PASSWORD=your_password
```

### Accessing Configuration

```python
from app.config.settings import settings

# Access settings
db_url = settings.database.url
app_name = settings.app.name
```

## Logging

### Using Loggers

```python
from app.core.logging_config import get_logger, LoggerMixin

# Get logger
logger = get_logger(__name__)
logger.info("Application started", user_id=123)

# Use mixin
class MyClass(LoggerMixin):
    def my_method(self):
        self.logger.info("Method called")
```

### Log Levels

- DEBUG: Detailed diagnostic information
- INFO: General informational messages
- WARNING: Warning messages for potential issues
- ERROR: Error messages for failures
- CRITICAL: Critical errors requiring immediate attention

## Error Handling

### User-Friendly Errors

```python
from app.core.logging_config import get_logger

logger = get_logger(__name__)

try:
    # Operation that might fail
    result = perform_operation()
except SpecificException as e:
    logger.error("Operation failed", error=str(e))
    raise UserFriendlyException("Unable to complete operation. Please try again.")
```

### Error Display

- Never show raw Python tracebacks to users
- Log technical details separately
- Provide actionable error messages
- Include error codes for support

## Performance

### Database Optimization

- Use indexes on frequently queried fields
- Avoid N+1 queries with eager loading
- Use connection pooling
- Monitor slow queries

### UI Performance

- Use background workers for long operations
- Avoid blocking the main thread
- Implement lazy loading for large datasets
- Cache expensive computations

## Security

### Best Practices

- Never commit secrets to repository
- Use environment variables for sensitive data
- Validate all user input
- Use parameterized queries
- Implement proper authentication/authorization
- Log security events
- Keep dependencies updated

### Password Security

- Use strong hashing algorithms (bcrypt, argon2)
- Never store plaintext passwords
- Implement password policies
- Use secure password reset flows

## Deployment

### Building Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build
pyinstaller --onefile --windowed --name "LIMS Core" --icon=assets/icon.ico app/main.py

# Output in dist/
```

### Installation Script

Create Windows installer using NSIS or Inno Setup.

### Database Setup

Provide database setup script for production:
- Create database
- Run migrations
- Seed initial data
- Configure backups

## Troubleshooting

### Common Issues

**Application won't start**
- Check Python version (3.13+)
- Verify all dependencies installed
- Check database connection
- Review logs in `logs/app.log`

**Database connection failed**
- Verify PostgreSQL is running
- Check connection settings in `.env`
- Ensure database exists
- Check firewall settings

**UI not displaying correctly**
- Verify PySide6 installation
- Check theme application
- Test with different screen resolutions
- Review widget stylesheets

**Tests failing**
- Ensure test database is configured
- Check all dependencies are installed
- Verify test fixtures are correct
- Run tests with verbose output

## Resources

### Documentation

- [PySide6 Documentation](https://doc.qt.io/qtforpython/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Pytest Documentation](https://docs.pytest.org/)

### Tools

- Code Editor: VS Code, PyCharm
- Database Tool: pgAdmin, DBeaver
- Git Client: GitKraken, SourceTree
- API Testing: Postman (for future API)

## Support

For development support:
- Internal documentation: `docs/`
- Code comments and docstrings
- Team communication channels
- Issue tracking system

---

**Remember:** This is a production application for healthcare. Quality, reliability, and user experience are paramount. Always test thoroughly before deploying changes.
