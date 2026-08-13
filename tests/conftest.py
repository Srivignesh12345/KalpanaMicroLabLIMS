"""
Pytest Configuration for LIMS Core
Sets up test fixtures and configuration
"""
import pytest
from pathlib import Path


@pytest.fixture
def project_root():
    """Fixture to get the project root directory"""
    return Path(__file__).parent.parent


@pytest.fixture
def test_data_dir(project_root):
    """Fixture to get the test data directory"""
    data_dir = project_root / "tests" / "data"
    data_dir.mkdir(exist_ok=True)
    return data_dir


@pytest.fixture
def temp_dir(tmp_path):
    """Fixture to get a temporary directory for tests"""
    return tmp_path
