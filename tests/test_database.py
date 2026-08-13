"""
Database Tests for LIMS Core
Tests database connection and management
"""
from unittest.mock import Mock, patch, MagicMock
from app.database.connection import DatabaseManager, db_manager


def test_database_manager_initialization():
    """Test that database manager can be initialized"""
    manager = DatabaseManager()
    assert manager is not None
    assert manager._engine is None
    assert manager._session_factory is None


def test_database_manager_singleton():
    """Test that db_manager returns the same instance"""
    manager1 = get_db_manager()
    manager2 = get_db_manager()
    assert manager1 is manager2


def test_database_initialize_success():
    """Test successful database initialization"""
    manager = DatabaseManager()
    
    with patch('app.database.connection.create_engine') as mock_create_engine:
        with patch('app.database.connection.sessionmaker') as mock_sessionmaker:
            mock_engine = Mock()
            mock_create_engine.return_value = mock_engine
            
            manager.initialize()
            
            assert manager._engine is not None
            assert manager._session_factory is not None
            mock_create_engine.assert_called_once()


def test_database_session_context():
    """Test database session context manager"""
    manager = DatabaseManager()
    
    with patch('app.database.connection.sessionmaker') as mock_sessionmaker:
        mock_session = MagicMock()
        mock_session_factory = Mock(return_value=mock_session)
        mock_sessionmaker.return_value = mock_session_factory
        
        manager._session_factory = mock_session_factory
        
        with manager.session():
            pass
        
        mock_session.commit.assert_called_once()
        mock_session.close.assert_called_once()


def test_database_close():
    """Test database connection closing"""
    manager = DatabaseManager()
    
    with patch('app.database.connection.create_engine') as mock_create_engine:
        mock_engine = Mock()
        mock_create_engine.return_value = mock_engine
        
        manager.initialize()
        manager.close()
        
        assert manager._engine is None
        assert manager._session_factory is None
        mock_engine.dispose.assert_called_once()


# Import at module level to avoid circular dependency
from app.database.connection import get_db_manager
