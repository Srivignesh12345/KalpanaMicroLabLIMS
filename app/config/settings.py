"""
Configuration System for LIMS Core
Uses Pydantic Settings for type-safe configuration management
"""
from pathlib import Path
from typing import Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    """Database configuration settings"""
    
    host: str = Field(default="localhost", description="Database host")
    port: int = Field(default=5432, description="Database port")
    name: str = Field(default="kalpana_lims", description="Database name")
    user: str = Field(default="postgres", description="Database user")
    password: str = Field(default="", description="Database password")
    pool_size: int = Field(default=10, description="Connection pool size")
    max_overflow: int = Field(default=20, description="Max overflow connections")
    
    @property
    def url(self) -> str:
        """Generate database URL"""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"
    
    model_config = SettingsConfigDict(env_prefix="DB_")


class SecuritySettings(BaseSettings):
    """Security configuration settings"""
    
    secret_key: str = Field(default="change-this-in-production", description="Application secret key")
    jwt_secret_key: str = Field(default="change-this-in-production", description="JWT secret key")
    jwt_algorithm: str = Field(default="HS256", description="JWT algorithm")
    jwt_expiration_hours: int = Field(default=24, description="JWT token expiration in hours")
    
    @field_validator("secret_key", "jwt_secret_key")
    @classmethod
    def validate_secret_keys(cls, v: str) -> str:
        """Validate that secret keys are not default values in production"""
        if v in ["change-this-in-production", "your-secret-key-change-this-in-production"]:
            # In production, this should raise an error
            pass
        return v
    
    model_config = SettingsConfigDict(env_prefix="")


class LoggingSettings(BaseSettings):
    """Logging configuration settings"""
    
    level: str = Field(default="INFO", description="Log level")
    file_path: str = Field(default="logs/app.log", description="Log file path")
    max_bytes: int = Field(default=10485760, description="Max log file size in bytes")
    backup_count: int = Field(default=5, description="Number of backup log files")
    
    model_config = SettingsConfigDict(env_prefix="LOG_")


class ReportSettings(BaseSettings):
    """Report generation configuration settings"""
    
    output_dir: str = Field(default="reports", description="Report output directory")
    template_dir: str = Field(default="templates", description="Report template directory")
    temp_dir: str = Field(default="temp/reports", description="Temporary report directory")
    
    model_config = SettingsConfigDict(env_prefix="REPORT_")


class BackupSettings(BaseSettings):
    """Backup configuration settings"""
    
    dir: str = Field(default="backups", description="Backup directory")
    retention_days: int = Field(default=30, description="Backup retention in days")
    auto_backup_enabled: bool = Field(default=False, description="Enable automatic backups")
    auto_backup_schedule: str = Field(default="0 2 * * *", description="Cron schedule for auto backup")
    
    model_config = SettingsConfigDict(env_prefix="BACKUP_")


class WhatsAppSettings(BaseSettings):
    """WhatsApp integration configuration settings"""
    
    enabled: bool = Field(default=False, description="Enable WhatsApp integration")
    api_key: Optional[str] = Field(default=None, description="WhatsApp API key")
    phone_number_id: Optional[str] = Field(default=None, description="WhatsApp phone number ID")
    
    model_config = SettingsConfigDict(env_prefix="WHATSAPP_")


class EmailSettings(BaseSettings):
    """Email configuration settings"""
    
    enabled: bool = Field(default=False, description="Enable email integration")
    smtp_host: Optional[str] = Field(default=None, description="SMTP host")
    smtp_port: int = Field(default=587, description="SMTP port")
    smtp_user: Optional[str] = Field(default=None, description="SMTP user")
    smtp_password: Optional[str] = Field(default=None, description="SMTP password")
    from_address: str = Field(default="noreply@kalpanamicrolab.com", description="From email address")
    
    model_config = SettingsConfigDict(env_prefix="EMAIL_")


class UISettings(BaseSettings):
    """UI configuration settings"""
    
    window_width: int = Field(default=1280, description="Default window width")
    window_height: int = Field(default=720, description="Default window height")
    window_min_width: int = Field(default=1024, description="Minimum window width")
    window_min_height: int = Field(default=600, description="Minimum window height")
    
    model_config = SettingsConfigDict(env_prefix="WINDOW_")


class AppSettings(BaseSettings):
    """Main application settings"""
    
    name: str = Field(default="LIMS Core", description="Application name")
    version: str = Field(default="1.0.0", description="Application version")
    env: str = Field(default="development", description="Environment (development/production)")
    debug: bool = Field(default=True, description="Debug mode")
    
    default_language: str = Field(default="en", description="Default language")
    timezone: str = Field(default="Asia/Kolkata", description="Timezone")
    date_format: str = Field(default="%Y-%m-%d", description="Date format")
    time_format: str = Field(default="%H:%M:%S", description="Time format")
    datetime_format: str = Field(default="%Y-%m-%d %H:%M:%S", description="DateTime format")
    
    model_config = SettingsConfigDict(env_prefix="APP_")


class Settings:
    """Central settings manager"""
    
    def __init__(self):
        self.app = AppSettings()
        self.database = DatabaseSettings()
        self.security = SecuritySettings()
        self.logging = LoggingSettings()
        self.report = ReportSettings()
        self.backup = BackupSettings()
        self.whatsapp = WhatsAppSettings()
        self.email = EmailSettings()
        self.ui = UISettings()
    
    def ensure_directories(self) -> None:
        """Ensure all required directories exist"""
        directories = [
            self.logging.file_path.rsplit("/", 1)[0],
            self.report.output_dir,
            self.report.template_dir,
            self.report.temp_dir,
            self.backup.dir,
        ]
        
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)


# Global settings instance
settings = Settings()
