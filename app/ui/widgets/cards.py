"""
Custom Card Widgets for LIMS Core
Reusable card components for content grouping
"""
from typing import Optional

from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout

from app.ui.theme import Colors


class Card(QFrame):
    """Base card component with consistent styling"""
    
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self) -> None:
        """Setup card UI"""
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BACKGROUND};
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 16px;
            }}
        """)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(16, 16, 16, 16)
        self.layout.setSpacing(12)


class StatCard(Card):
    """Card for displaying statistics/metrics"""
    
    def __init__(self, title: str, value: str, color: str = Colors.PRIMARY, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setup_stat_ui(title, value, color)
    
    def setup_stat_ui(self, title: str, value: str, color: str) -> None:
        """Setup stat card UI"""
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {Colors.TEXT_SECONDARY};
                padding: 2px 0;
            }}
        """)
        self.layout.addWidget(title_label)
        
        value_label = QLabel(value)
        value_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24pt;
                font-weight: 700;
                color: {color};
                padding: 8px 0;
            }}
        """)
        self.layout.addWidget(value_label)


class InfoCard(Card):
    """Card for displaying information"""
    
    def __init__(self, title: str, content: str, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setup_info_ui(title, content)
    
    def setup_info_ui(self, title: str, content: str) -> None:
        """Setup info card UI"""
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12pt;
                font-weight: 500;
                color: {Colors.TEXT_PRIMARY};
                padding: 4px 0;
            }}
        """)
        self.layout.addWidget(title_label)
        
        content_label = QLabel(content)
        content_label.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {Colors.TEXT_PRIMARY};
                padding: 2px 0;
            }}
        """)
        content_label.setWordWrap(True)
        self.layout.addWidget(content_label)


class StatusCard(Card):
    """Card for displaying status information"""
    
    def __init__(self, title: str, status: str, message: str = "", parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setup_status_ui(title, status, message)
    
    def setup_status_ui(self, title: str, status: str, message: str) -> None:
        """Setup status card UI"""
        # Determine status color
        status_colors = {
            "success": Colors.SUCCESS,
            "warning": Colors.WARNING,
            "danger": Colors.DANGER,
            "info": Colors.INFO,
        }
        status_color = status_colors.get(status.lower(), Colors.TEXT_SECONDARY)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12pt;
                font-weight: 500;
                color: {Colors.TEXT_PRIMARY};
                padding: 4px 0;
            }}
        """)
        self.layout.addWidget(title_label)
        
        status_label = QLabel(status)
        status_label.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                font-weight: 600;
                color: {status_color};
                padding: 4px 8px;
                background-color: {status_color}15;
                border-radius: 4px;
            }}
        """)
        self.layout.addWidget(status_label)
        
        if message:
            message_label = QLabel(message)
            message_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 9pt;
                    color: {Colors.TEXT_PRIMARY};
                    padding: 2px 0;
                }}
            """)
            message_label.setWordWrap(True)
            self.layout.addWidget(message_label)
