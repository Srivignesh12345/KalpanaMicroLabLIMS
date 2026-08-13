"""
Configuration Tests for LIMS Core
Tests application configuration and settings
"""
from app.config.settings import Settings, AppSettings, DatabaseSettings


def test_settings_initialization():
    """Test that settings can be initialized"""
    settings = Settings()
    assert settings is not None
    assert settings.app is not None
    assert settings.database is not None


def test_app_settings_defaults():
    """Test that application settings have correct defaults"""
    app_settings = AppSettings()
    assert app_settings.name == "LIMS Core"
    assert app_settings.version == "1.0.0"
    assert app_settings.env == "development"
    assert app_settings.debug is True


def test_database_settings_defaults():
    """Test that database settings have correct defaults"""
    db_settings = DatabaseSettings()
    assert db_settings.host == "localhost"
    assert db_settings.port == 5432
    assert db_settings.name == "kalpana_lims"
    assert db_settings.user == "postgres"


def test_database_url_generation():
    """Test that database URL is generated correctly"""
    db_settings = DatabaseSettings(
        host="testhost",
        port=5433,
        name="testdb",
        user="testuser",
        password="testpass"
    )
    expected_url = "postgresql://testuser:testpass@testhost:5433/testdb"
    assert db_settings.url == expected_url


def test_settings_ensure_directories(tmp_path):
    """Test that settings can create required directories"""
    import os
    from unittest.mock import patch
    
    settings = Settings()
    
    # Mock the directory paths to use temp directory
    with patch.object(settings.logging, 'file_path', str(tmp_path / "logs" / "app.log")):
        with patch.object(settings.report, 'output_dir', str(tmp_path / "reports")):
            with patch.object(settings.report, 'template_dir', str(tmp_path / "templates")):
                with patch.object(settings.report, 'temp_dir', str(tmp_path / "temp" / "reports")):
                    with patch.object(settings.backup, 'dir', str(tmp_path / "backups")):
                        settings.ensure_directories()
                        
                        # Verify directories were created
                        assert (tmp_path / "logs").exists()
                        assert (tmp_path / "reports").exists()
                        assert (tmp_path / "templates").exists()
                        assert (tmp_path / "temp" / "reports").exists()
                        assert (tmp_path / "backups").exists()
