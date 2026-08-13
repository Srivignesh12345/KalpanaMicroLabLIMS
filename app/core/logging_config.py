"""
Structured Logging Configuration for LIMS Core
Uses structlog for structured, contextual logging
"""
import logging
import sys
from pathlib import Path
from typing import Any

import structlog
from structlog.types import Processor

from app.config.settings import settings


def add_app_context(logger: Any, method_name: str, event_dict: dict) -> dict:
    """Add application context to log entries"""
    event_dict["app"] = settings.app.name
    event_dict["version"] = settings.app.version
    event_dict["environment"] = settings.app.env
    return event_dict


def add_log_level(logger: Any, method_name: str, event_dict: dict) -> dict:
    """Add log level to event dict"""
    event_dict["level"] = method_name.upper()
    return event_dict


def setup_logging() -> None:
    """Configure structured logging for the application"""
    
    # Ensure log directory exists
    log_file_path = Path(settings.logging.file_path)
    log_file_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        level=getattr(logging, settings.logging.level),
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.handlers.RotatingFileHandler(
                settings.logging.file_path,
                maxBytes=settings.logging.max_bytes,
                backupCount=settings.logging.backup_count,
                encoding="utf-8"
            )
        ]
    )
    
    # Configure structlog processors
    processors: list[Processor] = [
        # Add timestamp
        structlog.processors.TimeStamper(fmt="iso"),
        
        # Add log level
        add_log_level,
        
        # Add application context
        add_app_context,
        
        # Add logger name
        structlog.stdlib.add_logger_name,
        
        # Add call stack information if in debug mode
        structlog.processors.CallsiteParameterAdder(
            [
                structlog.processors.CallsiteParameter.FILENAME,
                structlog.processors.CallsiteParameter.FUNC_NAME,
                structlog.processors.CallsiteParameter.LINENO,
            ]
        ) if settings.app.debug else structlog.processors.drop_missing,
        
        # Handle exceptions
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        
        # Process message
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ]
    
    # Configure structlog
    structlog.configure(
        processors=processors,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Set up processor formatter for standard library
    formatter = structlog.stdlib.ProcessorFormatter(
        processor=structlog.dev.ConsoleRenderer(colors=settings.app.debug)
    )
    
    for handler in logging.root.handlers:
        handler.setFormatter(formatter)


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Get a structured logger for a specific module"""
    return structlog.get_logger(name)


class LoggerMixin:
    """Mixin class to add logging capability to any class"""
    
    @property
    def logger(self) -> structlog.stdlib.BoundLogger:
        """Get a logger for this class"""
        return get_logger(self.__class__.__name__)
