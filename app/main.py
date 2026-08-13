"""
Main Application Entry Point for LIMS Core
Kalpana Micro Lab LIMS - Desktop Laboratory Information Management System
"""
import sys

from PySide6.QtWidgets import QApplication

from app.config.settings import settings
from app.core.logging_config import setup_logging, get_logger
from app.database.connection import db_manager
from app.ui.theme import theme
from app.ui.windows.main_window import MainWindow


def initialize_application() -> None:
    """Initialize application components"""
    # Setup logging
    setup_logging()
    logger = get_logger(__name__)
    
    logger.info("Starting LIMS Core", version=settings.app.version, environment=settings.app.env)
    
    # Ensure required directories exist
    settings.ensure_directories()
    
    # Initialize database connection
    try:
        db_manager.initialize()
        logger.info("Database connection established")
    except Exception as e:
        logger.error("Failed to connect to database", error=str(e))
        # In production, we might want to show a user-friendly error dialog
        # For now, we'll continue and let the UI handle connection errors
    
    logger.info("Application initialized successfully")


def main() -> int:
    """Main application entry point"""
    # Initialize application components
    initialize_application()
    
    logger = get_logger(__name__)
    
    # Create Qt application
    app = QApplication(sys.argv)
    app.setApplicationName(settings.app.name)
    app.setApplicationVersion(settings.app.version)
    app.setOrganizationName("Kalpana Micro Lab")
    
    # Apply theme
    theme.apply_theme(app)
    app.setStyleSheet(theme.get_stylesheet())
    
    logger.info("Application theme applied")
    
    # Create and show main window
    try:
        main_window = MainWindow()
        main_window.show()
        logger.info("Main window displayed")
    except Exception as e:
        logger.error("Failed to create main window", error=str(e))
        return 1
    
    # Run application event loop
    exit_code = app.exec()
    
    # Cleanup
    logger.info("Shutting down application")
    db_manager.close()
    
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
