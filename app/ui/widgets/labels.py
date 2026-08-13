"""
Custom Label Widgets for LIMS Core
Reusable label components with consistent styling
"""
from typing import Optional

from PySide6.QtWidgets import QLabel

from app.ui.theme import Colors


class TitleLabel(QLabel):
    """Large title label for headings"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 18pt;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                padding: 8px 0;
            }}
        """)


class SubtitleLabel(QLabel):
    """Medium subtitle label"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 12pt;
                font-weight: 500;
                color: {Colors.TEXT_PRIMARY};
                padding: 4px 0;
            }}
        """)


class BodyLabel(QLabel):
    """Standard body text label"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {Colors.TEXT_PRIMARY};
                padding: 2px 0;
            }}
        """)


class SecondaryLabel(QLabel):
    """Secondary text label for less important information"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                color: {Colors.TEXT_SECONDARY};
                padding: 2px 0;
            }}
        """)


class StatusLabel(QLabel):
    """Status label with color coding"""
    
    def __init__(self, text: str, status: str = "info", parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self._set_status_style(status)
    
    def _set_status_style(self, status: str) -> None:
        """Set style based on status"""
        status_colors = {
            "success": Colors.SUCCESS,
            "warning": Colors.WARNING,
            "danger": Colors.DANGER,
            "info": Colors.INFO,
            "default": Colors.TEXT_SECONDARY,
        }
        
        color = status_colors.get(status.lower(), Colors.TEXT_SECONDARY)
        
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 9pt;
                font-weight: 600;
                color: {color};
                padding: 4px 8px;
                background-color: {color}15;
                border-radius: 4px;
            }}
        """)
    
    def set_status(self, status: str) -> None:
        """Update status and refresh styling"""
        self._set_status_style(status)


class CaptionLabel(QLabel):
    """Small caption label for metadata"""
    
    def __init__(self, text: str, parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setStyleSheet(f"""
            QLabel {{
                font-size: 8pt;
                color: {Colors.TEXT_SECONDARY};
                padding: 1px 0;
            }}
        """)
