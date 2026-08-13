"""
Logging Tests for LIMS Core
Tests logging configuration and functionality
"""
from app.core.logging_config import setup_logging, get_logger, LoggerMixin


def test_get_logger():
    """Test that a logger can be retrieved"""
    logger = get_logger("test_module")
    assert logger is not None
    assert logger.name == "test_module"


def test_logger_mixin():
    """Test that LoggerMixin provides logger property"""
    class TestClass(LoggerMixin):
        pass
    
    instance = TestClass()
    assert hasattr(instance, 'logger')
    assert instance.logger is not None
    assert instance.logger.name == "TestClass"


def test_multiple_loggers():
    """Test that multiple loggers can be created"""
    logger1 = get_logger("module1")
    logger2 = get_logger("module2")
    
    assert logger1.name == "module1"
    assert logger2.name == "module2"
    assert logger1 != logger2
