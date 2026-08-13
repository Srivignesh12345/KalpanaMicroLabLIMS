"""
Database Connection Management for LIMS Core
Handles SQLAlchemy engine and session management
"""
from contextlib import contextmanager
from typing import Generator

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.config.settings import settings
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class DatabaseManager:
    """Manages database connections and sessions"""
    
    def __init__(self):
        self._engine: Engine | None = None
        self._session_factory: sessionmaker | None = None
    
    def initialize(self) -> None:
        """Initialize database engine and session factory"""
        if self._engine is not None:
            logger.warning("Database engine already initialized")
            return
        
        logger.info("Initializing database connection", db_url=settings.database.url)
        
        self._engine = create_engine(
            settings.database.url,
            pool_size=settings.database.pool_size,
            max_overflow=settings.database.max_overflow,
            pool_pre_ping=True,  # Verify connections before using
            echo=settings.app.debug,  # Log SQL in debug mode
        )
        
        self._session_factory = sessionmaker(
            bind=self._engine,
            autocommit=False,
            autoflush=False,
        )
        
        logger.info("Database connection initialized successfully")
    
    @property
    def engine(self) -> Engine:
        """Get the database engine, initializing if necessary"""
        if self._engine is None:
            self.initialize()
        return self._engine
    
    @property
    def session_factory(self) -> sessionmaker:
        """Get the session factory, initializing if necessary"""
        if self._session_factory is None:
            self.initialize()
        return self._session_factory
    
    @contextmanager
    def session(self) -> Generator[Session, None, None]:
        """Provide a transactional scope around a series of operations"""
        session = self.session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    def close(self) -> None:
        """Close the database connection"""
        if self._engine is not None:
            logger.info("Closing database connection")
            self._engine.dispose()
            self._engine = None
            self._session_factory = None


# Global database manager instance
db_manager = DatabaseManager()


def get_db_manager() -> DatabaseManager:
    """Get the global database manager instance"""
    return db_manager


def get_session() -> Session:
    """Get a new database session"""
    return db_manager.session_factory()
