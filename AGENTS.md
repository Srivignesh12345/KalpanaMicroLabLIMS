# Agent Guide - LIMS Core

This file contains project-specific information for AI agents working on the LIMS Core project.

## Project Overview

**Project Name:** LIMS Core - Kalpana Micro Lab LIMS  
**Type:** Windows Desktop Application  
**Client:** Kalpana Micro Lab  
**Current Phase:** Phase 1 - Foundation  
**Version:** 1.0.0

## Technology Stack

- **Language:** Python 3.13+
- **GUI:** PySide6 (Qt)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0+
- **Migrations:** Alembic
- **Config:** Pydantic Settings
- **Logging:** Structlog
- **Testing:** Pytest
- **Packaging:** PyInstaller

## Architecture

### Clean Architecture Layers

1. **UI Layer** (`app/ui/`) - PySide6 components
2. **Services Layer** (`app/services/`) - Business logic
3. **Domain Layer** (`app/domain/`) - Business rules
4. **Repository Layer** (`app/repositories/`) - Data access
5. **Database Layer** (`app/database/`) - SQLAlchemy/PostgreSQL

### Key Patterns

- Repository Pattern for data access
- Service Layer for business logic
- Dependency Injection
- Mixin classes for common functionality

## Design System

### Color Palette

- **Primary:** #16A34A (Medical Green)
- **Background:** #FFFFFF (White)
- **Surface:** #F8FAFC (Light Gray)
- **Text Primary:** #1F2937
- **Text Secondary:** #64748B
- **Success:** #16A34A
- **Warning:** #F59E0B
- **Danger:** #DC2626

### Functional Icon Colors

- Dashboard: #16A34A (Green)
- Patients: #2563EB (Blue)
- Doctors: #0891B2 (Cyan)
- Billing: #F59E0B (Orange)
- Laboratory: #9333EA (Purple)
- Reports: #059669 (Emerald)

## Important Conventions

### File Organization

- Models in `app/models/`
- Repositories in `app/repositories/`
- Services in `app/services/`
- UI components in `app/ui/`
- Tests in `tests/`

### Naming Conventions

- Classes: PascalCase
- Functions/Methods: snake_case
- Constants: UPPER_SNAKE_CASE
- Private members: _leading_underscore

### Database Conventions

- All models inherit from `BaseModel`
- Use UUID primary keys
- Include timestamp fields (created_at, updated_at)
- Include audit fields (created_by, updated_by)
- Use soft delete where appropriate

### UI Conventions

- Use theme colors from `app.ui.theme.Colors`
- Create reusable widgets in `app/ui/widgets/`
- Apply consistent styling
- Follow layout guidelines

## Commands

### Development

```bash
# Run application
python app.py

# Run tests
pytest

# Run tests with coverage
pytest --cov=app --cov-report=html

# Format code
black app/ tests/

# Lint code
ruff check app/ tests/

# Type check
mypy app/
```

### Database

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# View migration history
alembic history
```

### Building

```bash
# Build Windows executable
pyinstaller --onefile --windowed --name "LIMS Core" --icon=assets/icon.ico app/main.py
```

## Configuration

### Environment File

Configuration is in `.env` file (copy from `.env.example`):

```bash
# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=kalpana_lims
DB_USER=postgres
DB_PASSWORD=your_password

# Application
APP_NAME=LIMS Core
APP_VERSION=1.0.0
APP_ENV=development
DEBUG=true
```

### Settings Access

```python
from app.config.settings import settings

# Database settings
db_url = settings.database.url

# Application settings
app_name = settings.app.name
```

## Key Files

### Entry Points

- `app.py` - Main entry point
- `app/main.py` - Application initialization
- `app/ui/windows/main_window.py` - Main window

### Configuration

- `app/config/settings.py` - Settings management
- `.env.example` - Environment template
- `alembic.ini` - Alembic configuration

### Core Components

- `app/core/logging_config.py` - Logging setup
- `app/database/connection.py` - Database connection
- `app/models/base.py` - Base model classes
- `app/repositories/base.py` - Base repository
- `app/ui/theme.py` - Design system

## Testing

### Test Structure

- `tests/conftest.py` - Pytest fixtures
- `tests/test_config.py` - Configuration tests
- `tests/test_database.py` - Database tests
- `tests/test_models.py` - Model tests
- `tests/test_logging.py` - Logging tests
- `tests/test_theme.py` - Theme tests

### Running Tests

Always run tests before committing changes:

```bash
pytest
```

## Current Status (Phase 1)

### Completed

- ✅ Repository structure
- ✅ Python environment setup
- ✅ PySide6 integration
- ✅ PostgreSQL configuration
- ✅ SQLAlchemy setup
- ✅ Alembic migration system
- ✅ Configuration system
- ✅ Logging system
- ✅ Application entry point
- ✅ Main window with sidebar
- ✅ Design system (white/green theme)
- ✅ Dashboard placeholder
- ✅ Reusable UI components
- ✅ Test framework
- ✅ Documentation

### Pending (Future Phases)

- Patient management
- Doctor management
- Test catalogue
- Package system
- Billing
- Sample collection
- Laboratory workflow
- Report generation
- Inventory
- Analytics
- Notifications
- User management
- WhatsApp integration
- Email integration

## Important Rules

### DO

- Follow clean architecture principles
- Write tests for new features
- Use dependency injection
- Apply consistent styling
- Log important events
- Handle errors gracefully
- Document complex logic

### DON'T

- Don't hardcode client-specific logic
- Don't put database queries in UI
- Don't expose database IDs in URLs
- Don't show raw tracebacks to users
- Don't commit secrets to repository
- Don't skip tests
- Don't break backward compatibility

## Business Context

### Client

**Kalpana Micro Lab** - Diagnostic laboratory requiring a comprehensive LIMS system.

### Domain

Diagnostic laboratory workflow:
1. Patient registration
2. Visit creation
3. Test ordering
4. Billing
5. Sample collection
6. Laboratory processing
7. Results entry
8. Verification
9. Report generation
10. Report delivery

### Key Requirements

- Patient must be created once (no duplicates)
- Visit-based organization
- Configurable test catalogue
- Package/profile system
- Professional report generation
- WhatsApp report sharing
- Role-based permissions
- Audit logging
- Backup system

## Deployment

### Target Environment

- Windows 10+
- PostgreSQL 12+
- Single workstation or network deployment

### Packaging

- PyInstaller for Windows executable
- NSIS or Inno Setup for installer
- Include all dependencies
- Configure database setup

## Support

### Documentation

- `README.md` - Project overview
- `docs/DEVELOPMENT.md` - Development guide
- `AGENTS.md` - This file

### Contact

- Project: Kalpana Micro Lab LIMS
- Support: info@kalpanamicrolab.com

## Notes for Agents

1. **Phase 1 Only:** Currently implementing foundation only. Do not implement business modules.
2. **Architecture First:** Always maintain clean architecture. UI should not contain business logic.
3. **Configurable:** Make everything configurable. Don't hardcode laboratory-specific information.
4. **Medical Theme:** Maintain white/green medical theme throughout.
5. **Quality First:** Write tests, follow conventions, ensure quality.
6. **Security:** Never expose sensitive data. Use proper authentication/authorization.
7. **Performance:** Keep UI responsive. Use background workers for long operations.
8. **Error Handling:** User-friendly errors only. Log technical details separately.

## Next Steps (After Phase 1)

1. Patient management module
2. Doctor management module
3. Test catalogue configuration
4. Package/profile system
5. Billing module
6. Sample collection tracking
7. Laboratory workflow
8. Report generation engine
9. Inventory management
10. Analytics dashboard

---

**Remember:** This is a production healthcare application. Quality, reliability, and user experience are critical. Always test thoroughly and follow best practices.
