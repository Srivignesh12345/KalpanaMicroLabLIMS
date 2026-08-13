"""
Header Widget for LIMS Core
Provides application header with title and status information
"""
from datetime import datetime

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from app.core.logging_config import LoggerMixin
from app.ui.theme import Colors, theme


class Header(LoggerMixin, QWidget):
    """Header widget for the main window"""
    
    # Signal for refresh action
    refresh_requested = Signal()
    
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._setup_ui()
        self._setup_timer()
    
    def _setup_ui(self) -> None:
        """Setup the header UI"""
        self.setFixedHeight(60)
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {theme.colors.BACKGROUND};
                border-bottom: 1px solid {theme.colors.BORDER};
            }}
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(15)
        
        # Page title
        self.page_title = QLabel("Dashboard")
        self.page_title.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_PRIMARY};
                font-size: 14pt;
                font-weight: bold;
                background-color: transparent;
            }}
        """)
        
        # Spacer
        layout.addStretch()
        
        # Database status
        self.db_status = self._create_status_label("Database: Connected", theme.colors.SUCCESS)
        
        # Date/time
        self.datetime_label = QLabel()
        self.datetime_label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_SECONDARY};
                font-size: 9pt;
                background-color: transparent;
            }}
        """)
        
        # Add widgets to layout
        layout.addWidget(self.page_title)
        layout.addWidget(self.db_status)
        layout.addWidget(self.datetime_label)
        
        # Update datetime
        self._update_datetime()
    
    def _create_status_label(self, text: str, color: str) -> QLabel:
        """Create a status label with colored indicator"""
        label = QLabel(text)
        label.setStyleSheet(f"""
            QLabel {{
                color: {theme.colors.TEXT_SECONDARY};
                font-size: 9pt;
                background-color: transparent;
                padding: 4px 12px;
                border: 1px solid {color};
                border-radius: 12px;
            }}
        """)
        return label
    
    def _setup_timer(self) -> None:
        """Setup timer for datetime updates"""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_datetime)
        self.timer.start(1000)  # Update every second
    
    def _update_datetime(self) -> None:
        """Update the datetime display"""
        now = datetime.now()
        datetime_str = now.strftime("%Y-%m-%d %H:%M:%S")
        self.datetime_label.setText(datetime_str)
    
    def set_page_title(self, title: str) -> None:
        """Set the current page title"""
        self.page_title.setText(title)
    
    def set_database_status(self, connected: bool) -> None:
        """Update database connection status"""
        if connected:
            self.db_status.setText("Database: Connected")
            self.db_status.setStyleSheet(f"""
                QLabel {{
                    color: {theme.colors.SUCCESS};
                    font-size: 9pt;
                    background-color: transparent;
                    padding: 4px 12px;
                    border: 1px solid {theme.colors.SUCCESS};
                    border-radius: 12px;
                }}
            """)
        else:
            self.db_status.setText("Database: Disconnected")
            self.db_status.setStyleSheet(f"""
                QLabel {{
                    color: {theme.colors.DANGER};
                    font-size: 9pt;
                    background-color: transparent;
                    padding: 4px 12px;
                    border: 1px solid {theme.colors.DANGER};
                    border-radius: 12px;
                }}
            """)
