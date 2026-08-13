"""
Model Tests for LIMS Core
Tests database models and mixins
"""
from datetime import datetime
import uuid
from app.models.base import BaseModel, TimestampMixin, UUIDMixin, SoftDeleteMixin, AuditMixin


def test_base_model_to_dict():
    """Test BaseModel to_dict method"""
    class TestModel(BaseModel):
        __tablename__ = "test"
        
        # Add a simple column for testing
        name = "test"
    
    # Create a mock instance
    instance = TestModel()
    instance.id = uuid.uuid4()
    instance.created_at = datetime.now()
    instance.updated_at = datetime.now()
    
    result = instance.to_dict()
    
    assert isinstance(result, dict)
    assert "id" in result
    assert "created_at" in result
    assert "updated_at" in result


def test_base_model_repr():
    """Test BaseModel __repr__ method"""
    class TestModel(BaseModel):
        __tablename__ = "test"
    
    instance = TestModel()
    test_id = uuid.uuid4()
    instance.id = test_id
    
    repr_str = repr(instance)
    assert "TestModel" in repr_str
    assert str(test_id) in repr_str


def test_uuid_mixin():
    """Test UUIDMixin provides UUID id"""
    class TestModel(UUIDMixin):
        __tablename__ = "test"
    
    # The mixin should provide the id field
    assert hasattr(TestModel, 'id')


def test_timestamp_mixin():
    """Test TimestampMixin provides timestamp fields"""
    class TestModel(TimestampMixin):
        __tablename__ = "test"
    
    # The mixin should provide timestamp fields
    assert hasattr(TestModel, 'created_at')
    assert hasattr(TestModel, 'updated_at')


def test_soft_delete_mixin():
    """Test SoftDeleteMixin provides soft delete fields"""
    class TestModel(SoftDeleteMixin):
        __tablename__ = "test"
    
    # The mixin should provide soft delete fields
    assert hasattr(TestModel, 'is_deleted')
    assert hasattr(TestModel, 'deleted_at')
    assert hasattr(TestModel, 'deleted_by')


def test_audit_mixin():
    """Test AuditMixin provides audit fields"""
    class TestModel(AuditMixin):
        __tablename__ = "test"
    
    # The mixin should provide audit fields
    assert hasattr(TestModel, 'created_by')
    assert hasattr(TestModel, 'updated_by')
