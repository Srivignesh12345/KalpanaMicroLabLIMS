"""
Base Repository for LIMS Core
Provides common database operations for all repositories
"""
from typing import Any, Generic, TypeVar

from sqlalchemy import Select, select
from sqlalchemy.orm import Session

from app.core.logging_config import LoggerMixin

# Generic type for model classes
ModelType = TypeVar("ModelType")


class BaseRepository(LoggerMixin, Generic[ModelType]):
    """Base repository with common CRUD operations"""
    
    def __init__(self, model: type[ModelType], session: Session):
        """
        Initialize repository with model and session
        
        Args:
            model: The SQLAlchemy model class
            session: The database session
        """
        self.model = model
        self.session = session
    
    def get_by_id(self, id: Any) -> ModelType | None:
        """
        Get a record by ID
        
        Args:
            id: The record ID
            
        Returns:
            The record if found, None otherwise
        """
        return self.session.get(self.model, id)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> list[ModelType]:
        """
        Get all records with pagination
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of records
        """
        statement = select(self.model).offset(skip).limit(limit)
        return list(self.session.execute(statement).scalars().all())
    
    def create(self, obj: ModelType) -> ModelType:
        """
        Create a new record
        
        Args:
            obj: The object to create
            
        Returns:
            The created object
        """
        self.session.add(obj)
        self.session.flush()
        self.session.refresh(obj)
        return obj
    
    def update(self, obj: ModelType) -> ModelType:
        """
        Update an existing record
        
        Args:
            obj: The object to update
            
        Returns:
            The updated object
        """
        self.session.flush()
        self.session.refresh(obj)
        return obj
    
    def delete(self, obj: ModelType) -> bool:
        """
        Delete a record
        
        Args:
            obj: The object to delete
            
        Returns:
            True if deleted successfully
        """
        self.session.delete(obj)
        self.session.flush()
        return True
    
    def count(self) -> int:
        """
        Count all records
        
        Returns:
            Number of records
        """
        statement = select(self.model)
        return self.session.execute(statement).scalars().count()
    
    def exists(self, id: Any) -> bool:
        """
        Check if a record exists by ID
        
        Args:
            id: The record ID
            
        Returns:
            True if record exists, False otherwise
        """
        return self.get_by_id(id) is not None
